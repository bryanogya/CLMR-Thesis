# W9.3B — Minimal Parking Flowchart Correction

Status: `W9_3B_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

Koreksi minimal diterapkan pada `Template_Skripsi/mainmatter/bab3.tex`. Struktur visual, gaya TikZ, label `fig:flowchart_parking`, parameter strategi parkir, dan narasi protokol pengujian dipertahankan.

## Koreksi

Alur kini mengevaluasi target aktif setelah perhitungan galat. Untuk Goal 1, kondisi `rho < epsilon_trans` menentukan perpindahan ke Goal 2; jika belum terpenuhi, kendali dihitung dan loop dilanjutkan. Untuk Goal 2, kondisi pose akhir `e_p <= epsilon_p` dan `|e_theta| <= 5 degrees` menentukan penghentian; jika belum terpenuhi, kendali tetap dihitung.

Konfirmasi selama 1 detik, interval hold 2 detik, batas waktu kendali aktif 30 detik, dan pencatatan metrik tidak dimasukkan ke diagram. Elemen-elemen tersebut tetap berada pada narasi protokol pengujian di luar flowchart.

Temuan W9.3A F-001 dan F-004 telah diselesaikan pada level representasi manuskrip. Tidak ada perubahan pada `parking_simulation.py`, controller, Bab IV, bibliografi, artefak eksperimen, atau evidence historis.

## Validasi

Validasi statis memastikan node keputusan, cabang Ya/Tidak, loop kontrol, label LaTeX, dan lingkungan `tikzpicture` tetap berpasangan. Seluruh CSV dan JSON evidence valid, hash protected files sesuai, dan `git diff --check` lulus. Kompilasi LaTeX tidak dijalankan sesuai instruksi; kompilasi manual tetap diperlukan.
