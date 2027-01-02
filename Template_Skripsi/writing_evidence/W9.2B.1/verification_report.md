# W9.2B.1 - High-Priority Figure Remediation

Status: W9_2B1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS.

Empat figure HIGH pada W9.2A telah diganti dengan ilustrasi TikZ orisinal di Bab II. Label lama dipertahankan dan aset raster/EPS lama tidak dihapus atau diubah.

## Perubahan

- F005 menggunakan kurva parabola konseptual untuk menunjukkan kandidat V(x) dengan minimum pada x=0 dan V(x)>0 untuk x tidak sama dengan 0.
- F006 menggunakan lingkaran delta/epsilon dan lintasan menuju x-bar sebagai ilustrasi konseptual dalam domain analisis; caption dan teks tidak menyatakan kestabilan global CLMR aktual.
- F008 menunjukkan perpindahan radial dari p_n ke p_d pada bidang koordinat ternormalisasi x_n-y_n.
- F009 menunjukkan perpindahan tangensial pada bidang koordinat ternormalisasi dan mempertahankan hubungan dengan model Brown-Conrady.

Citation key Hilhorst2015, Azizi2021, dan Shipitko2018 dipertahankan sebagai landasan teori, bukan sebagai atribusi terhadap diagram TikZ baru. Dengan demikian, citation tidak diperlakukan sebagai bukti izin penggunaan figure eksternal.

## Rekonsiliasi audit

W9.2A memiliki beberapa denominator. Provenance audit menghasilkan 4 HIGH, 7 MEDIUM, dan 12 INFO; technical audit menghasilkan 1 HIGH, 15 MEDIUM, dan 7 INFO; remediation queue menghasilkan 4 HIGH dan 8 MEDIUM sebagai 12 item unik. Angka agregat 4 HIGH, 16 MEDIUM, dan 23 INFO pada validation summary W9.2A adalah hitungan event lintas-register, bukan jumlah temuan unik. Keempat HIGH unik telah ditangani pada fase ini.

## Validasi dan batasan

Validasi statis memeriksa struktur figure, label lama, citation key, braces, environment, dan sintaks TikZ dasar. Tidak dilakukan kompilasi LaTeX. Diagram baru bersifat konseptual dan tidak merupakan hasil eksperimen, bukti kestabilan global, atau bukti validasi kamera.

Bab I, Bab III, Bab IV, bibliografi, kode produksi, data eksperimen, artefak kalibrasi/homografi, dan evidence historis tidak diubah. Simulasi, PyBullet, eksperimen fisik, kalibrasi ulang, uji statistik, dan kompilasi LaTeX otomatis berjumlah nol.
