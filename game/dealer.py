"""Penukaran kartu pribadi: oleh Player (penggantian) dan oleh CPU (otomatis).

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
    """Ganti kartu pemain di indeks tertentu dengan kartu teratas dek.
    Return (kartu_baru, dek_sisa)."""

    kartu_baru = kartu_pemain.copy()
    dek_sisa = dek.copy()

    for i in indeks:
        kartu_baru[i] = dek_sisa.pop(0)

    return kartu_baru, dek_sisa


def tentukan_jumlah_tukar(ranking: int) -> int:
    """Tentukan berapa kartu yang ditukar CPU berdasarkan ranking hand-nya.
    High Card/Pair -> 2, Two Pair -> 1, Straight/Flush -> 0."""

    if ranking == 0 or ranking == 1:
        return 2
    elif ranking == 2:
        return 1
    else:
        return 0


def pilih_kartu_untuk_dibuang(kartu_pemain: KartuPemain, kartu_komunitas: KartuKomunitas, jumlah_kartu: int) -> list:
    """Pilih indeks kartu CPU yang dibuang: kartu tunggal (tidak berpasangan
        dengan kartu lain) dengan nilai terendah."""
    if jumlah_kartu <= 0:
        return []

    semua_nilai = []
    for kartu in kartu_pemain:
        semua_nilai.append(kartu[0])
    for kartu in kartu_komunitas:
        semua_nilai.append(kartu[0])

    kartu_tunggal = []
    for indeks in range(len(kartu_pemain)):
        nilai = kartu_pemain[indeks][0]
        if semua_nilai.count(nilai) == 1:
            kartu_tunggal.append((nilai, indeks))


    kartu_tunggal.sort()
    indeks_dibuang = []
    for data in kartu_tunggal[:jumlah_kartu]:
        indeks_dibuang.append(data[1])

    indeks_dibuang.sort()
    return indeks_dibuang


def tukar_kartu_cpu(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPemain, Dek]:
    """Penukaran otomatis CPU: evaluasi hand, tentukan jumlah, pilih kartu,
    lalu tukar. Jika tidak perlu tukar, CPU tetap (stand)."""

    hand = kartu_pemain + komunitas
    ranking, _ = evaluasi_hand(hand)
    jumlah_kartu = tentukan_jumlah_tukar(ranking)

    if jumlah_kartu <= 0:
        return kartu_pemain.copy(), dek.copy()

    indeks_dibuang = pilih_kartu_untuk_dibuang(
        kartu_pemain,
        komunitas, 
        jumlah_kartu 
    )

    if not indeks_dibuang:
        return kartu_pemain.copy(), dek.copy()
    
    return tukar_kartu(kartu_pemain, dek, indeks_dibuang)
