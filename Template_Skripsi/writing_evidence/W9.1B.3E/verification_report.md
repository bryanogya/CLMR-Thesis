# W9.1B.3E — Execution Lineage and Technical Reconciliation

Status: `W9_1B3E_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

## Scope

Pemeriksaan dilakukan secara read-only terhadap evidence W9.1B.3C–D, runner, implementasi controller/evaluator, artefak final, serta implementasi ArUco/homografi. Tidak ada simulasi, PyBullet, pengujian fisik, kalibrasi ulang, uji statistik, atau kompilasi LaTeX.

## D-001 — Gain execution lineage

Lineage final dapat direkonstruksi. `run_phase9b2.py:130` membuat controller melalui `dlm_controller_with_gains` dan `bsc_controller_with_gains` dengan gain final. Runner tersebut menjalankan 228 eksekusi baru (`:131–156`) dan mengimpor 12 record pilot dari ledger (`:158–166`). Dua tahap pilot juga memakai gain yang sama: `run_phase9b1r2.py:42` dan `run_phase9b1r3.py:147–149`. Artefak final melaporkan 240 record valid, 120 pasangan, 241 invocation aktual, dan satu kegagalan infrastruktur.

Status: `RESOLVED_WITH_EVIDENCE`.

Jalur `dlm_integration.py`/`bsc_integration.py` memang mengimpor controller legacy dengan deklarasi gain berbeda, tetapi tidak ditemukan pada jalur pemanggilan `run_phase9b2.py`. Karena result JSON per eksekusi tidak menyimpan tuple gain, kesimpulan ini adalah provenance berbasis source runner dan manifest, bukan bukti gain per record yang diserialisasikan.

## D-002 — Rear-axle pose reference

`REAL/aruco_tracker.py:132–145` menghitung `center_pixel` dari pusat empat sudut marker, memetakan pusat tersebut melalui homografi, lalu mengeluarkan `x` dan `y` sebagai `arena_position`. Arah heading dihitung dari pusat marker ke midpoint sisi depan (`:133–140`). Tidak ditemukan transformasi rigid-body marker-to-rear-axle pada aliran REAL yang diperiksa. `camera_calibration.py:425–430` dan `:542–580` hanya menetapkan marker referensi pada bidang arena dan membangun homografi planar.

Status: `UNRESOLVED_INSUFFICIENT_EVIDENCE`.

Tidak diperbolehkan mengestimasi offset dari log atau menganggap `z_camera` sebagai koreksi parallax. Rekomendasi implementasi dan metodologi dipisahkan: tetapkan transformasi rigid-body berdasarkan geometri pemasangan yang diukur; evaluasi pengaruh ketinggian/parallax secara fisik atau dengan model kamera tervalidasi; lalu nyatakan titik input controller secara eksplisit.

## D-003 — Path-ratio lineage

`evaluation.py:19–23,94` mempertahankan field legacy `path_length_ratio` dengan orientasi `S_actual/S_ideal`. `evaluation_v2.py:8–13` mendefinisikan `path_length_ratio_thesis` sebagai `S_ideal/S_actual` dan menyimpan kedua definisi secara terpisah. `run_phase9b2.py:94–101` menulis field thesis-aligned dan mempertahankan `original_runner_path_length_ratio` sebagai provenance. Artefak `path_length_ratio_correction_report.json` menyatakan formula authoritative `S_ideal/S_actual`, actual path sebagai jumlah jarak rear-axle berturut-turut, dan mencakup 240 record.

Status: `RESOLVED_WITH_EVIDENCE`.

Field reciprocal tidak boleh dicampurkan ke tabel tesis. Penanganan denominator dan kegagalan harus tetap mengikuti implementasi; rasio lebih besar dari satu pada field legacy bukan bukti bahwa definisi thesis-aligned berubah.

## Rekomendasi

Tidak ada koreksi diterapkan. Koreksi berikut tetap menunggu persetujuan: (1) menambahkan gain provenance per record atau manifest eksplisit; (2) menetapkan transformasi marker-to-rear-axle dan evaluasi parallax; (3) memastikan seluruh tabel/grafik memakai `path_length_ratio_thesis` dan menamai field legacy secara eksplisit.

## Integritas

Delapan belas hash protected files dicatat dalam `protected_file_hashes.csv` dan seluruhnya cocok pada pemeriksaan ulang. Delapan CSV memiliki lebar baris konsisten, JSON valid, dan `git diff --check` berhasil. Working-tree modification `.gitignore` dan evidence W9.1A–W9.1B.3D yang telah ada dipertahankan.
