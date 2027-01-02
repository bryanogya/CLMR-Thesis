# W9.2B.1R - Targeted Figure Correction

Status: W9_2B1R_COMPLETE_WITH_DOCUMENTED_LIMITATIONS.

Empat figure TikZ pada Bab II dikoreksi tanpa mengubah label LaTeX atau aset lama.

- F005 memakai sumbu horizontal x dan menyatakan kurva sebagai contoh fungsi skalar V(x)=0.55x^2 yang positif definit untuk x tidak sama dengan 0.
- F006 memakai delta sebagai radius lingkaran dalam dan epsilon sebagai radius lingkaran luar. Lintasan konseptual dimulai di dalam delta, tetap di dalam epsilon, dan bergerak menuju titik kesetimbangan.
- F008 mengukur radius dari pusat (0,0). Titik p_n=(0.55,0.45) dan p_d=(0.88,0.72) segaris dengan faktor skala 1.6.
- F009 dipertahankan, dengan penjelasan eksplisit bahwa perpindahan tangensial tidak selalu tegak lurus terhadap arah radial.
- Keempat caption menyatakan bahwa ilustrasi dibuat oleh penulis. Citation key dipertahankan pada narasi teori, bukan pada atribusi figure.

Validasi statis terhadap braces, environment, TikZ, citation key, label, CSV, JSON, hash protected files, dan git diff --check lulus. Tidak dilakukan kompilasi LaTeX, simulasi, PyBullet, eksperimen fisik, kalibrasi, atau uji statistik.
