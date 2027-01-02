# W9.1C.3 — Rekonsiliasi Ilmiah Final Manuskrip

Status: `W9_1C3_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

Sembilan temuan pada `pending_manuscript_corrections.csv` telah ditangani pada Bab I–III. Tidak ada perubahan pada Bab IV, bibliografi, kode produksi, data eksperimen, artefak kalibrasi/homografi, atau evidence historis.

Koreksi substantif:

1. Patruno2024 kini dirujuk hanya untuk konteks robot omnidirectional; tidak ada inferensi bahwa kameranya omnidirectional.
2. Zhang2024 tetap digunakan untuk relevansi mekanisme BSC--SMC, tetapi klaim peningkatan dan keunggulan numerik yang tidak terverifikasi dihapus.
3. Klaim kamera overhead menggunakan Wiech2019 yang telah diverifikasi; Joon2023 tidak lagi dipakai untuk klaim tersebut.
4. Koordinat piksel, koordinat ternormalisasi, dan persamaan Brown--Conrady dibedakan secara eksplisit.
5. Konvensi ekstrinsik ditulis sebagai $X_c=RX_w+t$ dan pusat kamera sebagai $C=-R^Tt$.
6. Percepatan longitudinal maksimum dibedakan dari jerk, percepatan lateral, dan indikator keselamatan.
7. Rasio $R_L=S_{ideal}/S_{act}$ dipertahankan; interpretasi pada manuver gagal dibatasi.
8. Klaim kestabilan, akurasi, robustness, dan novelty dibatasi pada sumber, model, domain, dan konfigurasi pengujian.
9. Bahasa yang berorientasi pada proses audit diganti dengan kualifikasi ilmiah yang langsung dan alami pada bagian yang relevan.

## Rekonsiliasi mapping

Seluruh 99 mapping historis dari `consolidated_claim_source_mapping.csv` direpresentasikan pada `final_claim_source_alignment.csv`. Citation key diperiksa terhadap naskah terbaru; line historis dipertahankan sebagai provenance dan status recheck dicatat terpisah karena beberapa paragraf mengalami perubahan. Mapping dengan status historis mismatch atau akses terbatas tidak diubah menjadi dukungan penuh secara otomatis.

Pada pencocokan terhadap naskah terbaru, 96 mapping masih memiliki citation key aktif dan 3 mapping historis ditandai `MISSING`: Widyotriatmo2024, Andreev2023, dan Joon2023. Ketiganya dipertahankan dalam register sebagai provenance; status tersebut mencerminkan penghapusan atau penggantian sitasi yang telah dilakukan pada fase koreksi sumber, bukan penghilangan record audit.

## Batasan yang dipertahankan

Transformasi marker-to-rear-axle belum tervalidasi; pengaruh parallax belum diukur; Wu2025 dan Hassani2020 masih memiliki keterbatasan full-text; URL ganda Kim2024 dicatat tetapi bibliografi tidak diubah; dan validasi fisik belum selesai. Kesimpulan Lyapunov tetap dibatasi pada model kontinu ideal dengan asumsi domain dan invariansi yang relevan.

Validasi akhir: citation keys, label LaTeX, brace dan environment, CSV/JSON, hash protected files, serta `git diff --check` diperiksa. Tidak ada simulasi, PyBullet, eksperimen fisik, kalibrasi ulang, uji statistik, atau kompilasi LaTeX otomatis.
