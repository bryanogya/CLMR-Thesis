# W9.2A - Figure Inventory and Provenance Audit

Status: W9_2A_COMPLETE_WITH_DOCUMENTED_LIMITATIONS.

Audit ini bersifat read-only. Bab I tidak memuat lingkungan figure; Bab II dan Bab III memuat 23 lingkungan figure yang diaudit. Seluruh aset raster/PDF yang dirujuk ditemukan dengan path relatif terhadap direktori Template_Skripsi. Sebelas figure merupakan TikZ yang tertanam di manuskrip, satu penggunaan merupakan gabungan aset CAD, dan sepuluh penggunaan berupa figure eksternal atau memiliki citation key.

## Temuan utama

- Keberadaan file dan portabilitas path: 23/23 penggunaan figure memiliki sumber yang tersedia atau konten tertanam; tidak ditemukan absolute path.
- Provenance tidak sama dengan citation. Untuk figure eksternal, citation tersedia pada caption, tetapi kecocokan visual terhadap nomor figure publikasi dan izin penggunaan belum seluruhnya diverifikasi.
- Empat temuan HIGH memerlukan verifikasi sumber atau pembuatan ulang mandiri: Hilhorst2015, Azizi2021, dan dua figure Shipitko2018.
- Temuan MEDIUM terutama menyangkut pencocokan visual dan lisensi JetsonHacks2018, Ma2019, Gu2017, calibio2026, GarridoJurado2014, serta provenance dua raster tanpa citation pada Bab III.
- Diagram TikZ dan aset CAD diklasifikasikan sebagai buatan penulis atau derived design; status tersebut tidak dipakai sebagai bukti validasi eksperimental.

## Konsistensi teknis

Figure CLMR, Ackermann, bicycle, koordinat polar, distorsi kamera, ArUco, dan alur kontrol secara tekstual konsisten dengan bagian masing-masing. Namun, diagram pengaturan kamera dan arsitektur perangkat lunak tidak membuktikan bahwa transformasi marker-to-rear-axle atau koreksi parallax telah diimplementasikan dan divalidasi. Diagram juga tidak membuktikan collision avoidance, kestabilan global, atau validasi fisik.

Figure yang menggambarkan teori Lyapunov dan distorsi kamera masih memerlukan pencocokan terhadap sumber asli sebelum dapat dipastikan sebagai reproduksi/adaptasi yang sah. Aset CAD harus tetap disebut sebagai CAD-derived, bukan pengukuran fisik.

## Klasifikasi severity

- HIGH: 4 temuan provenance visual/licensing yang berpotensi memengaruhi atribusi atau izin.
- MEDIUM: 16 temuan terkait provenance, visual matching, atau interpretasi teknis terbatas.
- LOW: 0.
- INFO: 23 catatan preservasi atau keterbatasan tanpa kesalahan terkonfirmasi.

## Status integritas

Tidak ada manuskrip, bibliografi, gambar, kode produksi, artefak eksperimen, atau evidence historis yang dimodifikasi. Hash protected files direkam pada protected_file_hashes.csv. Evidence W9.1B.3C digunakan sebagai baseline, khususnya figure_attribution_provenance.csv.

Tidak ada simulasi, PyBullet, eksperimen fisik, kalibrasi ulang, uji statistik, atau kompilasi LaTeX otomatis. git diff --check lulus.

## Rekomendasi

Sebelum finalisasi akademik, prioritaskan empat figure HIGH untuk verifikasi sumber atau penggantian dengan diagram yang dibuat sendiri. Jangan menyimpulkan izin penggunaan hanya dari citation key atau keberadaan file lokal.

