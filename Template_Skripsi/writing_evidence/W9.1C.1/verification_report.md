# W9.1C.1 — Laporan Verifikasi Koreksi Ilmiah

Status: `W9_1C1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

Koreksi diterapkan hanya pada `mainmatter/bab1.tex`, `mainmatter/bab2.tex`, dan `mainmatter/bab3.tex`. Tidak ada perubahan pada bibliografi, Bab IV, kode produksi, artefak kalibrasi/homografi, data eksperimen, gain controller, atau evidence historis.

Koreksi utama:

- Angka literatur yang belum dapat diverifikasi pada tingkat teks lengkap dihapus dari klaim faktual atau dinyatakan sebagai informasi yang masih memerlukan verifikasi.
- Klaim ketidakmemadaian PID secara universal diganti dengan pernyataan yang bergantung pada model, domain, rancangan, dan kriteria evaluasi.
- Klaim kestabilan dari literatur dibatasi pada asumsi model dan domain masing-masing serta tidak diperluas otomatis ke CLMR tersampel, tersaturasi, berpindah target, dan multibenda.
- Deskripsi ArUco tidak lagi menggeneralisasi angka akurasi yang belum diverifikasi.
- Bab III menyatakan bahwa transformasi marker-to-rear-axle harus diukur dan divalidasi; implementasi tracker yang diperiksa belum menunjukkan transformasi tersebut.
- Argumen LaSalle dibatasi pada model kontinu ideal dengan kebutuhan verifikasi domain dan himpunan invarian.

Keputusan yang dipertahankan:

- Gain final DLM dan BSC serta provenance runner/manifest.
- 240 record valid, 120 kondisi berpasangan, 241 invocation, dan satu kegagalan infrastruktur.
- `path_length_ratio_thesis = S_ideal/S_actual`, dengan field legacy dipisahkan.
- Definisi global pointwise MRE dan RMSE dari W8C.2E.2.

Keterbatasan yang tersisa tercatat pada `remaining_limitations.csv`, terutama transformasi rear axle, efek parallax, verifikasi full-text literatur, dan batas penerapan pembuktian Lyapunov. Antrean metadata atau sumber baru dipindahkan ke W9.1C.2; tidak ada bibliography yang diubah.

Validasi yang dilakukan: pemeriksaan statis citation key dan label, parsing CSV/JSON, pemeriksaan hash protected files, dan `git diff --check`. Tidak ada simulasi, PyBullet, pengujian fisik, kalibrasi ulang, uji statistik baru, atau kompilasi LaTeX otomatis.
