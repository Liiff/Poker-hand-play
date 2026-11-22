"""Penukaran kartu pribadi: oleh Player (validasi + penggantian) dan oleh CPU (otomatis).

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
- Indeks kartu selalu dimulai dari 0 (kartu pribadi ke-1 = indeks 0).
- Yang boleh ditukar hanya kartu pribadi, dengan kartu dari dek. Kartu komunitas
  (dipegang bandar) tidak pernah ditukar.
"""

from game.evaluator import evaluasi_hand
from game.tipe import Dek, KartuKomunitas, KartuPemain


def tukar_kartu(kartu_pemain: KartuPemain, dek: Dek, indeks: list[int]) -> tuple[KartuPemain, Dek]:
    """Ganti kartu pribadi pada indeks tertentu dengan kartu teratas dari dek.

    Args:
        pribadi: Kartu pribadi lama. Tidak boleh diubah.
        dek: Dek sisa. Tidak boleh diubah.
        indeks: Indeks kartu pribadi yang diganti (mulai dari 0).

    Returns:
        Tuple (pribadi_baru, dek_sisa). Posisi kartu yang tidak diganti tetap.
    """
    # TODO
    raise NotImplementedError


def tentukan_jumlah_tukar(ranking: int) -> int:
    """Tentukan berapa kartu pribadi yang ingin ditukar CPU berdasarkan ranking hand-nya.

    Tabel: High Card (0) -> 2, Pair (1) -> 2, Two Pair (2) -> 1,
    Three of a Kind (3), Straight (4), Flush (5) -> 0.

    Returns:
        0, 1, atau 2.
    """
    # TODO
    raise NotImplementedError


def pilih_kartu_untuk_dibuang(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, jumlah: int) -> list[int]:
    jumlah_kartu_dibuang = max(0, jumlah)
    if jumlah_kartu_dibuang == 0:
        return []

    jumlah_kemunculan: dict[int, int] = {}
    for nilai, _ in kartu_pemain + komunitas:
        jumlah_kemunculan[nilai] = jumlah_kemunculan.get(nilai, 0) + 1

    kartu_tunggal = [
        (nilai, indeks)
        for indeks, (nilai, _) in enumerate(kartu_pemain)
        if jumlah_kemunculan[nilai] == 1
    ]
    kartu_tunggal.sort(key=lambda kartu: (kartu[0], kartu[1]))
    indeks_dibuang = [indeks for _, indeks in kartu_tunggal[:jumlah_kartu_dibuang]]
    return sorted(indeks_dibuang)


def tukar_kartu_cpu(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPemain, Dek]:
    hand = kartu_pemain + komunitas
    ranking, _ = evaluasi_hand(hand)
    jumlah_kartu = tentukan_jumlah_tukar(ranking)

    if jumlah_kartu <= 0:
        return kartu_pemain.copy(), dek.copy()

    indeks_dibuang = pilih_kartu_untuk_dibuang(
        kartu_pemain, 
        jumlah_kartu, 
        komunitas
    )

    if not indeks_dibuang:
        return kartu_pemain.copy(), dek.copy()
    
    return tukar_kartu(kartu_pemain, dek, indeks_dibuang)
