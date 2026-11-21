"""Alias tipe yang dipakai bersama oleh semua modul game/ dan main.py.

Mengubah isi file ini memengaruhi semua orang.

Aturan gameplay: bandar memegang 3 kartu komunitas, Player dan CPU masing-masing
mendapat 2 kartu pribadi. Hand yang dinilai = 2 kartu pribadi + 3 kartu komunitas.
"""


Kartu = tuple[int, str]                  # (nilai, suit), contoh (14, "♠") untuk A♠. Nilai 2-14.
KartuPribadi = list[Kartu]               # 2 kartu milik satu pemain (Player atau CPU)
KartuKomunitas = list[Kartu]             # 3 kartu yang dipegang bandar (terlihat semua), dipakai bersama
Hand = list[Kartu]                       # 5 kartu yang dinilai (pribadi + komunitas)
Dek = list[Kartu]                        # sisa kartu yang belum dibagi
HasilPenilaian = tuple[int, list[int]]   # (ranking 0-5, [nilai pembanding])
Pemenang = str                           # "pemain", "cpu", "seri"
