# W9.2B.2 - Figure Attribution and Technical Consistency Review

Status: W9_2B2_COMPLETE_WITH_DOCUMENTED_LIMITATIONS.

Review read-only ini menggunakan W9.2A dan W9.2B.1S sebagai baseline. Tidak ada manuskrip, bibliografi, aset gambar, kode produksi, artefak eksperimen, atau evidence historis yang diubah.

## Provenance

JetsonHacks2018, Ma2019, Gu2017, calibio2026, dan GarridoJurado2014 memiliki citation atau kandidat sumber dalam evidence sebelumnya, tetapi kecocokan visual, nomor figure, dan izin penggunaan belum diverifikasi pada fase ini. Citation diperlakukan sebagai atribusi tekstual, bukan bukti hak penggunaan gambar.

Ownership diagram-pcs1.png dan diagram-pcs.png tidak ditemukan dalam evidence yang tersedia. Keduanya masuk antrean konfirmasi pengguna dan tidak diganti.

Empat keterbatasan provenance dari W9.2B.1S tetap terbuka untuk lyapunov_graph.png, asymptotic.eps, rad-dist.png, dan tang-dist.png.

## Konsistensi teknis

Diagram Ackermann dan bicycle konsisten secara konseptual dengan persamaan manuskrip dan pemetaan curvature pada controller interface, tetapi review ini tidak membuktikan kecocokan visual terhadap sumber publikasi. Diagram polar konsisten dengan definisi rho, alpha, dan beta yang digunakan dalam Bab II–III.

Diagram kamera dan alur ArUco konsisten sebagai ilustrasi arsitektur yang direncanakan. Inspeksi read-only terhadap aruco_tracker.py menunjukkan bahwa pusat marker dipetakan ke arena dan arah dihitung dari marker; transformasi marker-to-rear-axle yang tervalidasi tidak ditemukan. Ini adalah keterbatasan implementasi/metodologi terkonfirmasi, bukan alasan untuk mengganti diagram.

Diagram arsitektur perangkat lunak konsisten dengan pemisahan kamera/PC dan kontrol, tetapi tidak membuktikan validasi fisik, latensi, marker-loss handling, atau keberhasilan komunikasi perangkat keras. Diagram algoritma parkir konsisten dengan state machine berbasis goal index dan predicate transisi pada parking_simulation.py, dengan detail terminal tetap harus dibaca sebagai implementasi-qualified.

## Severity dan rekomendasi

Temuan HIGH: 1 keterbatasan implementasi marker-to-rear-axle pada alur ArUco. Temuan MEDIUM: provenance lima citation figure, ownership dua raster, dan batas interpretasi arsitektur. Tidak ada kesalahan ilmiah figure yang memerlukan koreksi langsung dalam fase ini.

Tidak dilakukan penggantian gambar. Konfirmasi pengguna diperlukan hanya untuk ownership diagram-pcs1.png dan diagram-pcs.png.
