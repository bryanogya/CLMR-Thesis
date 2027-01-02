# W9.1C.2 — Rekonsiliasi Koreksi Bibliografi

Status: `W9_1C2_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

Bibliografi aktif diverifikasi dari `Template_Skripsi/Skripsi_main.tex`, yaitu `Template_Skripsi/new_ref.bib`. Tidak ada entri yang dihapus dan seluruh citation key dipertahankan.

## Rekonsiliasi sumber

Antrean W9.1C.1 tidak diperlakukan sebagai daftar sumber yang semuanya belum diperiksa. He2017, Li2024, Chenn2024, dan Wiech2019 telah menggunakan hasil pemeriksaan full-text W9.1B.3B.4–5. Tang2025 dibatasi pada bukti kuantitatif tingkat abstrak. Wu2025 dan Hassani2020 tetap memiliki keterbatasan akses teks lengkap.

## Koreksi metadata

Koreksi terverifikasi diterapkan pada DeLuca1998, Han2024, Chaudhry2025, epon2024, Moorthy2023, Sontag1998, Dumitrascu2011, Kim2024, dan GarridoJurado2014. URL dokumentasi OpenCV diperbarui ke versi 4.13.0 yang teridentifikasi dalam evidence. Tanggal historis OpenCV, MathWorks, Basler, dan calib.io tidak dipaksakan; field tanggal yang tidak terbukti dihapus atau diberi catatan keterbatasan.

Niu2024 tidak diubah karena DOI masih berupa kandidat yang memerlukan konfirmasi publisher. Hassani2020 dan Tang2025 juga tidak diubah pada metadata yang belum didukung secara penuh.

## Antrean W9.1C.3

Sembilan temuan manuskrip dicatat, meliputi Patruno2024, Zhang2024, Joon2023, konvensi Brown--Conrady, vektor translasi ekstrinsik, pemisahan percepatan dan jerk, rasio panjang lintasan pada manuver gagal, klaim umum tentang kestabilan/akurasi/novelty, serta penyederhanaan bahasa audit full-text. Bab I–IV tidak diubah pada fase ini.

Validasi statis mencakup parsing BibTeX, keunikan citation key, normalisasi DOI yang dikoreksi, parsing CSV/JSON, hash protected files, dan `git diff --check`. Tidak ada simulasi, pengujian fisik, uji statistik, kalibrasi ulang, atau kompilasi LaTeX otomatis.
