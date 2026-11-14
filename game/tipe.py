"""Alias tipe yang dipakai bersama oleh semua modul game/ dan main.py.

Mengubah isi file ini memengaruhi semua orang.
"""


Kartu = tuple[int, str]                  # (nilai, suit), contoh (14, "♠") untuk A♠. Nilai 2-14.
Hand = list[Kartu]                       # 5 kartu milik satu pemain
Dek = list[Kartu]                        # sisa kartu yang belum dibagi
HasilPenilaian = tuple[int, list[int]]   # (ranking 0-9, [nilai pembanding])
Pemenang = str                           # "pemain", "bandar", "seri"
