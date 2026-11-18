"""Dek kartu: membuat, mengocok, dan membagi.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
"""

import random

from game.tipe import Dek, Kartu


def buat_dek() -> Dek:
    """Buat dek standar 52 kartu.

    Returns:
        List 52 tuple (nilai, suit). Nilai 2-14 (J=11, Q=12, K=13, A=14),
        suit salah satu dari "♠", "♥", "♦", "♣". Tidak ada kartu ganda.
    """
    raise NotImplementedError("buat_dek belum dikerjakan")


def kocok_dek(dek: Dek) -> Dek:
    """Acak urutan dek.

    Args:
        dek: Dek yang akan diacak. Tidak boleh diubah.

    Returns:
        Dek BARU dengan isi yang sama, urutan teracak.
    """
    raise NotImplementedError("kocok belum dikerjakan")


def bagi_kartu(dek: Dek, jumlah_kartu: int) -> tuple[list[Kartu], Dek]:
    """Ambil n kartu teratas dari dek.

    Args:
        dek: Dek sumber. Tidak boleh diubah.
        n: Jumlah kartu yang diambil.

    Returns:
        Tuple (kartu_yang_diambil, dek_sisa). Contoh bagi(dek, 5) -> (hand, sisa).
    """
    raise NotImplementedError("bagi belum dikerjakan")
