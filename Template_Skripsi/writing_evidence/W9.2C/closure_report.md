# W9.2C - Figure Audit Closure

Status: W9_2_COMPLETE_WITH_DOCUMENTED_LIMITATIONS.

Audit figure Bab I-III dikonsolidasikan dari W9.2A, W9.2B.1S, dan W9.2B.2. Seluruh 23 figure dipertahankan. Tidak ada manuskrip, bibliografi, aset gambar, kode produksi, atau evidence historis yang diubah.

Konfirmasi pengguna menyelesaikan UQ-001 dan UQ-002 dengan status AUTHOR_CONFIRMED_SELF_CREATED untuk diagram-pcs1.png dan diagram-pcs.png. Keduanya tidak lagi berada dalam antrean provenance eksternal.

Sembilan penggunaan figure eksternal tetap memiliki keterbatasan provenance atau izin: clmr, Ackermann, bicycle, Lyapunov graph, asymptotic stability, radial distortion, tangential distortion, chessboard, dan ArUco. Keberadaan citation tidak diperlakukan sebagai bukti izin penggunaan.

Keterbatasan marker-to-rear-axle, parallax akibat perbedaan tinggi marker dan bidang homografi, serta validasi arsitektur fisik diteruskan ke fase validasi fisik. Diagram kamera, ArUco, dan software architecture dipertahankan sebagai diagram konseptual/rancangan, bukan bukti validasi fisik.

Status penyelesaian dibedakan sebagai berikut:
- Terselesaikan: konfirmasi ownership dua raster, path dan keberadaan aset, konsistensi konseptual figure, dan preservasi seluruh aset.
- Keputusan pengguna: diagram-pcs1.png dan diagram-pcs.png adalah buatan sendiri.
- Terbuka: provenance/licensing figure eksternal dan validasi fisik marker offset, parallax, latency, marker-loss handling, serta actuator behavior.

Validasi CSV, JSON, protected-file hashes, dan git diff --check lulus. Tidak ada simulasi, eksperimen fisik, atau kompilasi LaTeX otomatis.
