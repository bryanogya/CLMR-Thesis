# Audit Metodologi Lokalisasi

- Arsitektur fisik yang direncanakan: kamera overhead dan ArUco marker.
- Simulator: pose dari simulator, bukan hasil kamera.
- Encoder roda, odometri roda, dan fusi sensor berbasis odometri: tidak digunakan.
- Dictionary yang dinyatakan: `DICT_4X4_50`.
- Transformasi marker-to-rear-axle: diperlukan, tetapi offset fisik tidak tersedia sebagai pengukuran tervalidasi.
- Kalibrasi chessboard dan MRE: dijelaskan sebagai prosedur; hasil fisik, jumlah citra aktual, koefisien, dan error terukur tidak tersedia sebagai bukti final.
- Marker loss, stale pose, communication interruption, dan emergency stop: tidak dapat diklasifikasikan sebagai implemented-and-verified dari bukti yang tersedia.
- Homography atau koreksi marker-height: tidak boleh dianggap otomatis menghilangkan error perspektif; validasi fisik tetap diperlukan.
