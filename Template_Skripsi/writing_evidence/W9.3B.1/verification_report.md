# W9.3B.1 — Flowchart Layout Correction

Status: `W9_3B1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

Perubahan terbatas pada layout TikZ `fig:flowchart_parking` dan definisi naratif `\varepsilon_p`. Node `Selesai (Stop)` kini berada di bawah node evaluasi pose akhir. Node `Hitung Kontrol` dipertahankan pada kolom kanan. Cabang Ya dari evaluasi pose menuju Stop, sedangkan cabang Tidak menuju Hitung Kontrol.

Jalur feedback dari transisi Goal 1 dan dari keluaran PWM diarahkan melalui sisi luar diagram menuju pembaruan pose. Gaya hitam-putih, caption, label LaTeX, dan struktur node utama dipertahankan. Confirmation time, hold 2 detik, timeout, dan pencatatan metrik tidak dimasukkan ke flowchart.

Validasi statis memastikan 13 node, 15 koneksi, pasangan `tikzpicture`, label `fig:flowchart_parking`, dan referensi silang tetap valid. Seluruh CSV/JSON serta protected-file hashes tervalidasi dan `git diff --check` lulus. Kompilasi LaTeX tidak dijalankan.
