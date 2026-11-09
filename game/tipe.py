"""Alias tipe yang dipakai bersama oleh semua modul game/ dan main.py.

Mengubah isi file ini memengaruhi semua orang. Catat dulu di docs/GAME_DESIGN.md.
"""

from typing import Literal

Kartu = tuple[int, str]            # (nilai, suit), contoh (14, "♠") untuk A♠. Nilai 2-14.
Hand = list[Kartu]                 # 5 kartu milik satu pemain
Dek = list[Kartu]                  # sisa kartu yang belum dibagi
HasilEvaluasi = tuple[int, list[int]]   # (ranking 0-9, [nilai pembanding])
Hasil = Literal["pemain", "bandar", "seri"]
