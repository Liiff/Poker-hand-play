"""Dek kartu: membuat, mengocok, dan membagi.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
"""

import random

from game.tipe import Dek, Kartu


def buat_dek() -> Dek:
    """Buat dek standar 52 kartu (nilai 2-14, 4 suit), tanpa kartu ganda."""

    dek = [(nilai, suit) for suit in ["♠️", "♥️", "♣️", "♦️"] for nilai in range(2, 15)]

    return dek


def kocok_dek(dek: Dek) -> Dek:
    """Kembalikan salinan dek dengan urutan diacak. Dek asli tidak berubah."""

    dek_kocok = dek.copy()
    random.shuffle(dek_kocok)

    return dek_kocok


def bagi_kartu(dek: Dek, jumlah_kartu: int) -> tuple[list[Kartu], Dek]:
    """Ambil kartu teratas sebanyak jumlah_kartu. Return (kartu_diambil, dek_sisa)."""
    
    dek_sisa = dek.copy()
    hand = dek_sisa[:jumlah_kartu]
    del dek_sisa[:jumlah_kartu]

    return hand, dek_sisa
    