# Ringkasan perubahan Git W8C.1

- Branch: `writing/w8c`.
- Baseline sebelum W8C.1: `22fedbf91e85582d52fa09b6e6ade6e56c069ad7`.
- Perubahan manuscript pada tahap ini: `Template_Skripsi/mainmatter/bab4.md` saja.
- `bab1.tex`, `bab2.tex`, dan `bab3.tex` tetap pada hash W8C.1 sebelum-edit.
- `bab4.tex` tidak berubah dan hash terlindungi tetap `F502F39AD222B3D074F196AED0477CFE20C2A97D0AC7A96F3DC253522C077DAF`.
- Perubahan W8C sebelumnya tetap berada di working tree dan tidak dipisahkan atau dihapus.
- `git diff --check`: lulus; peringatan CRLF pada `bab2.tex` berasal dari working copy yang sudah ada.

Diff incremental terhadap backup Bab IV tersedia pada `W8C1_manuscript_changes.diff`. Diff cumulative Git tetap mencakup perubahan W8C dan W8C.1.
