# W9.3A — Final Manuscript Integration Review

Status: `W9_3A_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

Audit ini dilaksanakan secara read-only pada branch `writing/w9c`. Bab I--IV, bibliografi, kode produksi, gambar, artefak eksperimen, dan evidence historis tidak diubah. Tidak ada simulasi, klien PyBullet, eksperimen fisik, kalibrasi, uji statistik, atau kompilasi LaTeX yang dijalankan.

## Hasil utama

Sebagian besar hubungan lintas bab konsisten. Nilai gain final DLM dan BSC, definisi MRE/RMSE, rancangan 120 kondisi berpasangan, 240 record valid dari 241 invocation, pemisahan kegagalan infrastruktur, serta definisi `S_ideal/S_actual` telah selaras dengan evidence W9.1 dan W9.2.

Satu temuan baru berseverity HIGH ditemukan pada diagram alir `fig:flowchart_parking` di `bab3.tex:833-861`. Cabang `Target == Goal 1?` yang bernilai `Tidak` diarahkan ke `Selesai (Stop)`. Implementasi `parking_simulation.py:138-149` dan narasi `bab3.tex:879-887` menunjukkan bahwa ketika Goal 1 aktif dan kondisi transisi terpenuhi, target diganti ke Goal 2 dan kendali dilanjutkan. Setelah Goal 2 aktif, sistem harus mengevaluasi kriteria terminal, bukan berhenti hanya karena target bukan Goal 1. Temuan ini direkomendasikan untuk koreksi gambar/algoritma pada fase berikutnya; tidak ada koreksi diterapkan pada W9.3A.

Draft `bab4.md` memuat 24 placeholder gambar (Gambar 4.1--4.24). Placeholder tersebut telah diberi sumber atau status ketersediaan pada draft, tetapi tetap merupakan dependency presentasi untuk integrasi akhir. Hal ini dicatat sebagai temuan LOW, bukan sebagai kesalahan numerik atau ilmiah.

Beberapa istilah proses seperti audit, evidence, dan ledger masih muncul dalam narasi Bab IV. Temuan ini dicatat sebagai kebutuhan penyuntingan LOW karena dapat dipadatkan menjadi narasi akademik, tetapi tidak mengubah substansi hasil.

## Konsistensi dan batasan

Tidak ditemukan kontradiksi baru pada target parkir, radius transisi, protokol terminal, rancangan Monte Carlo, gain final, definisi MRE/RMSE, atau pemisahan simulasi dan rencana eksperimen fisik. Keterbatasan marker-to-rear-axle/parallax, lokalisasi ArUco fisik, provenance beberapa gambar, settling time presisi, path-ratio pada manuver gagal, dan domain pembuktian Lyapunov telah ada pada evidence sebelumnya sehingga dicatat sebagai limitation register, bukan temuan baru.

## Validasi

CSV dan JSON evidence W9.3A telah divalidasi secara struktural. Hash protected files dicatat dalam `protected_file_hashes.csv`; tidak ada file protected yang dimodifikasi. `git diff --check` dinyatakan lulus. Status kesiapan akhir tesis tidak dinilai pada fase ini karena koreksi flowchart, integrasi figure, dan keputusan editorial masih menunggu persetujuan pengguna.

Evidence lanjutan untuk W9.3A terdapat pada register CSV di direktori ini. Fase W9.3A dihentikan sesuai instruksi.
