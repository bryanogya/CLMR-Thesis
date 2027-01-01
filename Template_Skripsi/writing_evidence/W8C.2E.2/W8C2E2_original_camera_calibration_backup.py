# -*- coding: utf-8 -*-
import cv2
import numpy as np
import os
import glob
import json

CHESSBOARD_SIZE = (9, 6)
SQUARE_SIZE_MM = 25.0

CALIB_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(CALIB_DIR, "calib_images")
OUTPUT_DIR = os.path.join(CALIB_DIR, "calib_output")

os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_images(image_dir, pattern="*.jpg"):
    files = sorted(glob.glob(os.path.join(image_dir, pattern)))
    images = []
    for f in files:
        img = cv2.imread(f)
        if img is None:
            print(f"[WARN] Gagal membaca: {f}")
            continue
        images.append((f, img))
    print(f"[INFO] Total gambar dimuat: {len(images)}")
    return images


def find_chessboard_corners(images, pattern_size):
    objpoints = []
    imgpoints = []
    objp = np.zeros((pattern_size[0] * pattern_size[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0:pattern_size[0], 0:pattern_size[1]].T.reshape(-1, 2)
    objp *= SQUARE_SIZE_MM / 1000.0

    valid_images = []
    for path, img in images:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        ret, corners = cv2.findChessboardCorners(gray, pattern_size, None)
        if ret:
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
            corners = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            objpoints.append(objp)
            imgpoints.append(corners)
            valid_images.append(path)
            cv2.drawChessboardCorners(img, pattern_size, corners, ret)
            print(f"[OK] {os.path.basename(path)}")
        else:
            print(f"[SKIP] {os.path.basename(path)} — pola tidak ditemukan")

    print(f"[INFO] Gambar valid: {len(valid_images)} / {len(images)}")
    return objpoints, imgpoints, valid_images


def calibrate(objpoints, imgpoints, img_shape):
    ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, img_shape, None, None
    )
    return ret, mtx, dist, rvecs, tvecs


def evaluate_calibration(objpoints, imgpoints, mtx, dist, rvecs, tvecs):
    mean_error = 0.0
    for i in range(len(objpoints)):
        imgpoints2, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], mtx, dist)
        error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2) / len(imgpoints2)
        mean_error += error
    mean_error /= len(objpoints)
    print(f"[INFO] Mean reprojection error: {mean_error:.4f} pixels")
    return mean_error


def save_calibration(mtx, dist, output_dir, mean_err=None):
    calib_file = os.path.join(output_dir, "calibration.npz")
    np.savez(calib_file, mtx=mtx, dist=dist)
    print(f"[SIMPAN] {calib_file}")

    meta = {
        "camera_matrix": mtx.tolist(),
        "distortion_coefficients": dist.tolist(),
        "chessboard_size": list(CHESSBOARD_SIZE),
        "square_size_mm": SQUARE_SIZE_MM,
        "mean_reprojection_error": float(mean_err) if mean_err is not None else None,
    }
    meta_file = os.path.join(output_dir, "calibration_meta.json")
    with open(meta_file, "w") as f:
        json.dump(meta, f, indent=2)
    print(f"[SIMPAN] {meta_file}")


def live_undistort_check():
    """Membuka live stream kamera untuk memverifikasi apakah garis sudah benar-benar lurus."""
    calib_file = os.path.join(OUTPUT_DIR, "calibration.npz")
    if not os.path.exists(calib_file):
        print("[ERROR] File kalibrasi belum ada! Jalankan kalibrasi terlebih dahulu.")
        return

    data = np.load(calib_file)
    mtx = data["mtx"]
    dist = data["dist"]

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Kamera tidak ditemukan.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # Ambil 1 frame untuk menghitung optimal camera matrix
    ret, frame = cap.read()
    if not ret:
        return
    h, w = frame.shape[:2]
    # alpha=0: crop hitam di tepi; alpha=1: pertahankan semua piksel
    newcameramtx, _ = cv2.getOptimalNewCameraMatrix(mtx, dist, (w, h), 0, (w, h))
    mapx, mapy = cv2.initUndistortRectifyMap(mtx, dist, None, newcameramtx, (w, h), 5)

    print("\n" + "=" * 60)
    print("LIVE PREVIEW UJI DISTORSI:")
    print("  - Kiri: Kamera Asli (Melengkung/Distorted)")
    print("  - Kanan: Hasil Koreksi (Undistorted - Lurus)")
    print("  - Garis kisi-kisi merah membantu mengecek apakah garis lantai/papan lurus.")
    print("  - Tekan 'q' untuk keluar.")
    print("=" * 60 + "\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Remap jauh lebih cepat dan ringan dibanding cv2.undistort() setiap frame
        undistorted = cv2.remap(frame, mapx, mapy, cv2.INTER_LINEAR)

        # Gambar garis grid panduan pada frame hasil undistort
        vis_undist = undistorted.copy()
        for x in range(0, w, 160):
            cv2.line(vis_undist, (x, 0), (x, h), (0, 0, 255), 1)
        for y in range(0, h, 120):
            cv2.line(vis_undist, (0, y), (w, y), (0, 0, 255), 1)

        cv2.putText(frame, "ASLI (RAW)", (30, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
        cv2.putText(vis_undist, "UNDISTORTED (LURUS)", (30, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # Gabungkan berdampingan (side-by-side) dengan ukuran diperkecil agar muat di layar
        combined = np.hstack((frame, vis_undist))
        combined_small = cv2.resize(combined, (1280, 360))

        cv2.imshow("Verifikasi Kalibrasi (Kiri: Asli | Kanan: Koreksi)", combined_small)
        if (cv2.waitKey(1) & 0xFF) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


def save_chessboard_visualization(images, objpoints, imgpoints, mtx, dist, output_dir):
    vis_dir = os.path.join(output_dir, "chessboard_vis")
    os.makedirs(vis_dir, exist_ok=True)
    for i, (path, img) in enumerate(images):
        if i < len(objpoints):
            img_vis = img.copy()
            cv2.drawChessboardCorners(img_vis, CHESSBOARD_SIZE, imgpoints[i], True)
            out_path = os.path.join(vis_dir, f"vis_{i:03d}.jpg")
            cv2.imwrite(out_path, img_vis)


import time


def interactive_capture():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Kamera tidak ditemukan.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    count = 0
    target_count = 50  # Otomatis berhenti setelah 25 foto bagus terkumpul
    last_auto_capture_time = 0
    capture_cooldown_sec = 5  # Beri jeda 1.8 detik antar foto agar Anda sempat mengubah posisi

    print("\n" + "=" * 60)
    print("MODE CAPTURE OTOMATIS AKTIF:")
    print("  - Cukup pegang dan ubah-ubah posisi/sudut papan catur di depan kamera.")
    print("  - Begitu pola papan catur terdeteksi stabil, foto akan tersimpan otomatis!")
    print(f"  - Target foto: {target_count} gambar (atau tekan 'q' untuk selesai lebih awal).")
    print("  - Anda juga tetap bisa menekan 'c' untuk capture manual jika diinginkan.")
    print("=" * 60 + "\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        ret_cb, corners = cv2.findChessboardCorners(gray, CHESSBOARD_SIZE, None)

        display = frame.copy()
        current_time = time.time()
        time_since_last = current_time - last_auto_capture_time

        if ret_cb:
            cv2.drawChessboardCorners(display, CHESSBOARD_SIZE, corners, ret_cb)
            
            # Cek apakah sudah lewat masa cooldown untuk capture otomatis
            if time_since_last >= capture_cooldown_sec:
                fname = os.path.join(IMG_DIR, f"calib_{count:03d}.jpg")
                cv2.imwrite(fname, frame)
                count += 1
                last_auto_capture_time = current_time
                print(f"[AUTO-CAPTURE {count}/{target_count}] {os.path.basename(fname)} tersimpan!")
                
                # Visualisasi kilatan hijau saat foto berhasil diambil
                cv2.rectangle(display, (0, 0), (display.shape[1], display.shape[0]), (0, 255, 0), 8)
                
                if count >= target_count:
                    print(f"\n[+] Target {target_count} foto tercapai!")
                    break
            else:
                sisa_waktu = capture_cooldown_sec - time_since_last
                status_text = f"Pola OK! Ubah posisi... Auto-capture in {sisa_waktu:.1f}s [{count}/{target_count}]"
                cv2.putText(display, status_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(
                display,
                f"Posisikan papan catur ke kamera... [{count}/{target_count}]",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2,
            )

        cv2.imshow("Calibration Capture (AUTO MODE)", display)
        key = cv2.waitKey(1) & 0xFF

        # Tetap bisa manual capture pakai tombol 'c'
        if key == ord("c") and ret_cb:
            fname = os.path.join(IMG_DIR, f"calib_{count:03d}.jpg")
            cv2.imwrite(fname, frame)
            count += 1
            last_auto_capture_time = current_time
            print(f"[MANUAL CAPTURE {count}/{target_count}] {os.path.basename(fname)}")
            if count >= target_count:
                break
        elif key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"\n[INFO] Selesai! Total foto tersimpan: {count} gambar di {IMG_DIR}")


def run_calibration():
    print("=" * 50)
    print("KALIBRASI KAMERA — CHESSBOARD + ARUCO REFERENCE")
    print("=" * 50)

    print("\n[STEP 1] Memuat gambar chessboard...")
    images = load_images(IMG_DIR)
    if len(images) < 10:
        print("[WARN] Kurang dari 10 gambar. Hasil kalibrasi mungkin tidak akurat.")
        print("[HINT] Ambil lebih banyak gambar dengan pola catur terlihat penuh.")

    print("\n[STEP 2] Mencari sudut papan catur...")
    objpoints, imgpoints, valid = find_chessboard_corners(images, CHESSBOARD_SIZE)
    if len(objpoints) < 5:
        print("[ERROR] Terlalu sedikit gambar valid. Periksa pencahayaan dan pola catur.")
        return

    img_shape = images[0][1].shape[:2][::-1]

    print("\n[STEP 3] Menjalankan kalibrasi kamera...")
    ret, mtx, dist, rvecs, tvecs = calibrate(objpoints, imgpoints, img_shape)
    if not ret:
        print("[ERROR] Kalibrasi gagal.")
        return

    print(f"\n[RESULT] Camera Matrix:\n{mtx}")
    print(f"[RESULT] Distortion Coefficients:\n{dist.ravel()}")

    print("\n[STEP 4] Evaluasi akurasi kalibrasi...")
    mean_err = evaluate_calibration(objpoints, imgpoints, mtx, dist, rvecs, tvecs)

    print("\n[STEP 5] Menyimpan hasil kalibrasi...")
    save_calibration(mtx, dist, OUTPUT_DIR, mean_err)

    print("\n[STEP 6] Menyimpan visualisasi undistorted...")
    # Selesai kalibrasi, visualisasi tersimpan di disk
    print("[INFO] Evaluasi visual disimpan di direktori calib_output.")

    print("\n[STEP 7] Menyimpan visualisasi chessboard...")
    save_chessboard_visualization(images, objpoints, imgpoints, mtx, dist, OUTPUT_DIR)

    print("\n" + "=" * 50)
    print("KALIBRASI SELESAI.")
    print(f"Mean Reprojection Error: {mean_err:.4f} pixels")
    print(f"Hasil disimpan di: {OUTPUT_DIR}")
    print("=" * 50)


def run_aruco_reference_calibration():
    """
    Kalibrasi Ekstrinsik: Menghitung Matriks Homography (Piksel -> Koordinat Dunia/Arena).
    
    Caranya:
    1. Taruh 4 marker ArUco referensi di 4 pojok arena (ID 10, 11, 12, 13).
    2. Ukur posisi fisik masing-masing marker di arena (dalam meter).
    3. Kamera mendeteksi posisi piksel pusat tiap marker.
    4. OpenCV menghitung Homography H: (u, v) pixel -> (X, Y) meter arena.
    5. Simpan H dan metadata ke file.
    """
    print("\n" + "=" * 60)
    print("KALIBRASI EKSTRINSIK — HOMOGRAPHY CAMERA KE ARENA")
    print("=" * 60)

    # Koordinat DUNIA NYATA (meter) setiap marker referensi arena
    # Sesuaikan dengan pengukuran fisik Anda!
    # Format: { marker_id: (X_dunia_meter, Y_dunia_meter) }
    # ARENA_WORLD_COORDS = {
    #     2: (0.0,  0.0),   # Pojok Kiri Atas (Origin)
    #     3: (2.5,  0.0),   # Pojok Kanan Atas
    #     4: (0.0,  1.5),   # Pojok Kiri Bawah
    #     5: (2.5,  1.5),   # Pojok Kanan Bawah
    # }
    
    ARENA_WORLD_COORDS = {
        2: (0.075, 0.075),  # Pojok Kiri Atas (Origin)
        3: (2.425, 0.075),  # Pojok Kanan Atas
        4: (0.075, 1.425),  # Pojok Kiri Bawah
        5: (2.425, 1.425),  # Pojok Kanan Bawah
    }

    # Muat parameter kalibrasi intrinsik
    calib_file = os.path.join(OUTPUT_DIR, "calibration.npz")
    if not os.path.exists(calib_file):
        print("[ERROR] Kalibrasi intrinsik belum ada! Jalankan mode 2 terlebih dahulu.")
        return
    data = np.load(calib_file)
    mtx = data["mtx"]
    dist = data["dist"]

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Kamera tidak ditemukan.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    parameters = cv2.aruco.DetectorParameters()
    detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

    captured_pixel_centers = {}
    expected_ids = set(ARENA_WORLD_COORDS.keys())

    print(f"\n[INFO] Pastikan 4 marker ID {sorted(expected_ids)} sudah terpasang di 4 pojok arena.")
    print("[INFO] Layout arena:")
    print("        ID 2 (0.075, 0.075) ---- ID 3 (2.425, 0.075)")
    print("              |                       |")
    print("              |   ARENA 2.5 x 1.5 m  |")
    print("              |                       |")
    print("        ID 4 (0.075, 1.425) ---- ID 5 (2.425, 1.425)")
    print("\n[INFO] Tekan 'c' untuk capture semua marker yang terlihat.")
    print("[INFO] Tekan 'q' untuk selesai dan hitung homography.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Koreksi distorsi lensa dulu sebelum deteksi
        h, w = frame.shape[:2]
        newcameramtx, _ = cv2.getOptimalNewCameraMatrix(mtx, dist, (w, h), 0, (w, h))
        undistorted = cv2.undistort(frame, mtx, dist, None, newcameramtx)

        corners, ids, _ = detector.detectMarkers(undistorted)
        display = undistorted.copy()

        detected_ref = set()
        if ids is not None:
            cv2.aruco.drawDetectedMarkers(display, corners, ids)
            for i, marker_id in enumerate(ids.flatten()):
                c = corners[i][0]
                cx = float(c[:, 0].mean())
                cy = float(c[:, 1].mean())
                color = (0, 255, 0) if marker_id in expected_ids else (128, 128, 128)
                cv2.circle(display, (int(cx), int(cy)), 8, color, -1)
                label = f"ID:{marker_id} ({cx:.0f},{cy:.0f})"
                cv2.putText(display, label, (int(cx) + 10, int(cy) - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
                if marker_id in expected_ids:
                    detected_ref.add(marker_id)

        # Status indicator
        for mid in sorted(expected_ids):
            world_xy = ARENA_WORLD_COORDS[mid]
            status = "[OK]" if mid in captured_pixel_centers else ("[TERLIHAT]" if mid in detected_ref else "[TIDAK TERLIHAT]")
            color = (0, 255, 0) if mid in captured_pixel_centers else ((0, 255, 255) if mid in detected_ref else (0, 0, 255))
            row = sorted(expected_ids).index(mid)
            cv2.putText(display, f"{status} Marker ID {mid} -> Dunia {world_xy}",
                        (20, 40 + row * 28), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        cv2.putText(display, "Tekan 'c'=Capture Semua | 'q'=Selesai",
                    (20, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.imshow("Kalibrasi Ekstrinsik Homography", display)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c') and ids is not None:
            for i, marker_id in enumerate(ids.flatten()):
                if marker_id in expected_ids:
                    c = corners[i][0]
                    cx = float(c[:, 0].mean())
                    cy = float(c[:, 1].mean())
                    captured_pixel_centers[int(marker_id)] = (cx, cy)
                    print(f"  [CAPTURE] Marker ID {marker_id}: piksel ({cx:.1f}, {cy:.1f}) "
                          f"-> dunia {ARENA_WORLD_COORDS[int(marker_id)]} m")
            if expected_ids.issubset(set(captured_pixel_centers.keys())):
                print("[+] Semua 4 marker berhasil di-capture!")
                break
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    if len(captured_pixel_centers) < 4:
        print(f"[-] Hanya {len(captured_pixel_centers)}/4 marker yang ter-capture. Homography dibatalkan.")
        return

    # Susun titik piksel dan titik dunia
    pixel_pts = []
    world_pts = []
    for mid in sorted(expected_ids):
        px, py = captured_pixel_centers[mid]
        wx, wy = ARENA_WORLD_COORDS[mid]
        pixel_pts.append([px, py])
        world_pts.append([wx, wy])

    pixel_pts = np.array(pixel_pts, dtype=np.float64)
    world_pts = np.array(world_pts, dtype=np.float64)

    # Hitung Matriks Homography (Piksel -> Meter Arena)
    H, mask = cv2.findHomography(pixel_pts, world_pts)
    if H is None:
        print("[-] Gagal menghitung Homography. Periksa kembali posisi marker.")
        return

    # Validasi: transform balik titik piksel dan bandingkan dengan koordinat dunia
    print("\n[VALIDASI HOMOGRAPHY]")
    max_err = 0.0
    for mid in sorted(expected_ids):
        px, py = captured_pixel_centers[mid]
        pt_pixel = np.array([[[px, py]]], dtype=np.float64)
        pt_world = cv2.perspectiveTransform(pt_pixel, H)[0][0]
        expected = ARENA_WORLD_COORDS[mid]
        err = np.sqrt((pt_world[0] - expected[0])**2 + (pt_world[1] - expected[1])**2)
        max_err = max(max_err, err)
        print(f"  Marker ID {mid}: piksel->dunia=({pt_world[0]:.4f}, {pt_world[1]:.4f}) m "
              f"| expected=({expected[0]}, {expected[1]}) | error={err*100:.2f} cm")

    print(f"\n  Max Reprojection Error: {max_err*100:.2f} cm")

    # Simpan ke file
    H_file = os.path.join(OUTPUT_DIR, "homography.npz")
    np.savez(H_file, H=H, pixel_pts=pixel_pts, world_pts=world_pts)
    print(f"\n[SIMPAN] {H_file}")

    meta_file = os.path.join(OUTPUT_DIR, "homography_meta.json")
    with open(meta_file, "w") as f:
        json.dump({
            "homography_matrix": H.tolist(),
            "arena_width_m": 2.5,
            "arena_height_m": 1.5,
            "reference_markers": {
                str(mid): {
                    "pixel": list(captured_pixel_centers[mid]),
                    "world_m": list(ARENA_WORLD_COORDS[mid])
                } for mid in sorted(expected_ids)
            },
            "max_reprojection_error_m": float(max_err)
        }, f, indent=2)
    print(f"[SIMPAN] {meta_file}")
    print("\n[+] Kalibrasi ekstrinsik selesai! File homography.npz siap digunakan.")
    print("[+] Gunakan cv2.perspectiveTransform(pixel_coords, H) untuk konversi posisi robot.")


def validate_homography_with_aruco(
    test_marker_world_coords,
    camera_index=0,
    output_filename="homography_validation.json",
):
    """Validate an existing homography with independently positioned markers.

    ``test_marker_world_coords`` maps additional ArUco IDs to their measured
    arena coordinates in meters, for example ``{20: (1.25, 0.75)}``.
    Press ``c`` to evaluate the currently visible test markers or ``q`` to
    cancel. This function never recalculates or overwrites the homography.
    """
    if not test_marker_world_coords:
        raise ValueError("test_marker_world_coords tidak boleh kosong.")

    test_marker_world_coords = {
        int(marker_id): (float(world_xy[0]), float(world_xy[1]))
        for marker_id, world_xy in test_marker_world_coords.items()
    }

    homography_file = os.path.join(OUTPUT_DIR, "homography.npz")
    calibration_file = os.path.join(OUTPUT_DIR, "calibration.npz")
    if not os.path.exists(homography_file):
        raise FileNotFoundError(f"File homography tidak ditemukan: {homography_file}")
    if not os.path.exists(calibration_file):
        raise FileNotFoundError(f"File intrinsic tidak ditemukan: {calibration_file}")

    homography_data = np.load(homography_file)
    if "H" not in homography_data:
        raise KeyError(f"File homography tidak memiliki array 'H': {homography_file}")
    H = homography_data["H"]
    if H.shape != (3, 3):
        raise ValueError(f"Ukuran matriks homography tidak valid: {H.shape}")

    calibration_data = np.load(calibration_file)
    mtx = calibration_data["mtx"]
    dist = calibration_data["dist"]

    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError(f"Kamera tidak dapat dibuka pada index {camera_index}.")

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    detector = cv2.aruco.ArucoDetector(
        aruco_dict, cv2.aruco.DetectorParameters()
    )
    expected_ids = set(test_marker_world_coords)
    captured_pixel_centers = {}

    print("\nVALIDASI HOMOGRAPHY")
    print(f"Marker uji: {sorted(expected_ids)}")
    print("Tekan 'c' untuk mengukur marker yang terlihat atau 'q' untuk batal.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                raise RuntimeError("Gagal membaca frame dari kamera.")

            height, width = frame.shape[:2]
            new_camera_matrix, _ = cv2.getOptimalNewCameraMatrix(
                mtx, dist, (width, height), 0, (width, height)
            )
            undistorted = cv2.undistort(
                frame, mtx, dist, None, new_camera_matrix
            )
            corners, ids, _ = detector.detectMarkers(undistorted)
            display = undistorted.copy()
            detected_centers = {}

            if ids is not None:
                cv2.aruco.drawDetectedMarkers(display, corners, ids)
                for marker_corners, marker_id_array in zip(corners, ids.flatten()):
                    marker_id = int(marker_id_array)
                    if marker_id not in expected_ids:
                        continue
                    marker_corners = marker_corners[0]
                    center = marker_corners.mean(axis=0)
                    detected_centers[marker_id] = (
                        float(center[0]), float(center[1])
                    )

            for row, marker_id in enumerate(sorted(expected_ids)):
                status = (
                    "[TERLIHAT]"
                    if marker_id in detected_centers
                    else "[TIDAK TERLIHAT]"
                )
                cv2.putText(
                    display,
                    f"{status} ID {marker_id} -> {test_marker_world_coords[marker_id]}",
                    (20, 35 + row * 28),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0) if marker_id in detected_centers else (0, 0, 255),
                    2,
                )

            cv2.putText(
                display,
                "Tekan 'c'=Validasi | 'q'=Batal",
                (20, height - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2,
            )
            cv2.imshow("Validasi Homography", display)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("c"):
                if not expected_ids.issubset(detected_centers):
                    missing_ids = sorted(expected_ids - set(detected_centers))
                    print(f"[WARN] Marker belum terlihat: {missing_ids}")
                    continue
                captured_pixel_centers = detected_centers
                break
            if key == ord("q"):
                print("[INFO] Validasi dibatalkan.")
                return None
    finally:
        cap.release()
        cv2.destroyAllWindows()

    validation_rows = []
    for marker_id in sorted(expected_ids):
        pixel_center = captured_pixel_centers[marker_id]
        measured_world = np.asarray(
            [test_marker_world_coords[marker_id]], dtype=np.float64
        ).reshape(1, 1, 2)
        predicted_world = cv2.perspectiveTransform(
            np.asarray([pixel_center], dtype=np.float64).reshape(1, 1, 2), H
        )[0, 0]
        error_m = float(np.linalg.norm(predicted_world - measured_world[0, 0]))
        validation_rows.append(
            {
                "marker_id": marker_id,
                "pixel": list(pixel_center),
                "expected_world_m": list(measured_world[0, 0]),
                "predicted_world_m": predicted_world.tolist(),
                "error_m": error_m,
                "error_cm": error_m * 100.0,
            }
        )

    errors_m = [row["error_m"] for row in validation_rows]
    result = {
        "homography_file": homography_file,
        "marker_count": len(validation_rows),
        "mean_error_m": float(np.mean(errors_m)),
        "max_error_m": float(np.max(errors_m)),
        "results": validation_rows,
    }
    output_file = os.path.join(OUTPUT_DIR, output_filename)
    with open(output_file, "w") as file:
        json.dump(result, file, indent=2)

    print(f"[SIMPAN] Hasil validasi: {output_file}")
    print(f"[INFO] Mean error: {result['mean_error_m'] * 100:.2f} cm")
    print(f"[INFO] Max error: {result['max_error_m'] * 100:.2f} cm")
    return result


def run_homography_validation_menu():
    """Collect test-marker coordinates and start independent validation."""
    print("\n" + "=" * 60)
    print("VALIDASI AKURASI HOMOGRAPHY")
    print("=" * 60)
    print("Masukkan marker ArUco tambahan dan koordinat dunia hasil pengukuran.")
    print("Gunakan ID yang berbeda dari marker kalibrasi: 2, 3, 4, dan 5.")

    marker_count_text = input("Jumlah marker uji [minimal 1]: ").strip()
    try:
        marker_count = int(marker_count_text)
    except ValueError as exc:
        raise ValueError("Jumlah marker harus berupa bilangan bulat.") from exc
    if marker_count < 1:
        raise ValueError("Jumlah marker uji minimal 1.")

    marker_world_coords = {}
    for index in range(marker_count):
        print(f"\nMarker uji {index + 1}/{marker_count}")
        marker_id_text = input("  ID ArUco: ").strip()
        try:
            marker_id = int(marker_id_text)
            x_world = float(input("  X dunia (m): ").strip())
            y_world = float(input("  Y dunia (m): ").strip())
        except ValueError as exc:
            raise ValueError("ID, X, dan Y harus berupa angka yang valid.") from exc
        if marker_id in marker_world_coords:
            raise ValueError(f"ID marker duplikat: {marker_id}")
        marker_world_coords[marker_id] = (x_world, y_world)

    return validate_homography_with_aruco(marker_world_coords)


if __name__ == "__main__":
    print("=" * 60)
    print("PROGRAM KALIBRASI KAMERA LENGKAP")
    print("=" * 60)
    print("Pilih mode:")
    print("  1. Capture foto papan catur (Otomatis)")
    print("  2. Jalankan perhitungan kalibrasi (Intrinsic)")
    print("  3. LIVE PREVIEW UJI KOREKSI DISTORSI (Cek apakah garis sudah lurus)")
    print("  4. Capture ArUco reference markers (Extrinsic)")
    print("  5. Hapus semua foto lama di calib_images/ (Reset)")
    print("  6. Uji akurasi homography dengan marker tambahan")

    choice = input("\nMasukkan pilihan [1-6]: ").strip()

    if choice == "1":
        interactive_capture()
    elif choice == "2":
        run_calibration()
    elif choice == "3":
        live_undistort_check()
    elif choice == "4":
        run_aruco_reference_calibration()
    elif choice == "6":
        run_homography_validation_menu()
    elif choice == "5":
        old_files = glob.glob(os.path.join(IMG_DIR, "*.jpg"))
        for f in old_files:
            try:
                os.remove(f)
            except Exception:
                pass
        print(f"[+] Berhasil menghapus {len(old_files)} foto lama di {IMG_DIR}.")
    else:
        print("Pilihan tidak valid.")
