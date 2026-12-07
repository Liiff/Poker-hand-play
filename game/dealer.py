"""Penukaran kartu pribadi: oleh Player (penggantian) dan oleh CPU (otomatis).

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
- Indeks kartu selalu dimulai dari 0 (kartu pribadi ke-1 = indeks 0).
- Yang boleh ditukar hanya kartu pribadi, dengan kartu dari dek. Kartu komunitas
  (dipegang bandar) tidak pernah ditukar.
"""

from game.evaluator import evaluasi_hand
from game.tipe import Dek, KartuKomunitas, KartuPribadi


def tukar_kartu(kartu_pemain: KartuPribadi, dek: Dek, daftar_indeks: list[int]) -> tuple[KartuPribadi, Dek]:
    """Ganti kartu pemain di indeks tertentu dengan kartu teratas dek.
    Return (kartu_baru, dek_sisa)."""

    kartu_baru = kartu_pemain.copy()
    dek_sisa = dek.copy()

    for indeks_kartu in daftar_indeks:
        kartu_baru[indeks_kartu] = dek_sisa.pop(0)

    return (kartu_baru, dek_sisa)


def tentukan_jumlah_tukar(ranking: int) -> int:
    """Tentukan berapa kartu yang ditukar CPU berdasarkan ranking hand-nya.
    High Card/Pair tukar 2, Two Pair tukar 1, Straight/Flush tidak perlu ditukar."""

    if ranking == 0 or ranking == 1:
        return 2
    elif ranking == 2:
        return 1
    else:
        return 0


def pilih_kartu_untuk_dibuang(kartu_pemain: KartuPribadi, kartu_komunitas: KartuKomunitas, jumlah_kartu: int) -> list[int]:
    """Pilih indeks kartu CPU yang dibuang: kartu tunggal (tidak berpasangan dengan kartu lain) dengan nilai terendah."""
    
    if jumlah_kartu <= 0:
        return []

    semua_nilai = []
    for kartu in kartu_pemain:
        semua_nilai.append(kartu[0])
    for kartu in kartu_komunitas:
        semua_nilai.append(kartu[0])

    kartu_tunggal = []
    for indeks_kartu in range(len(kartu_pemain)):
        nilai = kartu_pemain[indeks_kartu][0]
        if semua_nilai.count(nilai) == 1:
            kartu_tunggal.append((nilai, indeks_kartu))

    kartu_tunggal.sort()
    indeks_dibuang = []
    for data in kartu_tunggal[:jumlah_kartu]:
        indeks_dibuang.append(data[1])

    indeks_dibuang.sort()
    return indeks_dibuang


def tukar_kartu_cpu(kartu_cpu: KartuPribadi, kartu_komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPribadi, Dek]:
    """Penukaran otomatis CPU: evaluasi hand, tentukan jumlah, pilih kartu, lalu tukar. 
    Jika tidak perlu tukar, CPU tetap (stand)."""

    hand = kartu_cpu.copy()
    hand.extend(kartu_komunitas)

    hasil_evaluasi = evaluasi_hand(hand)
    ranking = hasil_evaluasi[0]
    jumlah_kartu = tentukan_jumlah_tukar(ranking)

    if jumlah_kartu <= 0:
        hasil = (kartu_cpu.copy(), dek.copy())
        return hasil

    indeks_dibuang = pilih_kartu_untuk_dibuang(kartu_cpu, kartu_komunitas, jumlah_kartu)

    if len(indeks_dibuang) == 0:
        hasil = (kartu_cpu.copy(), dek.copy())
        return hasil

    return tukar_kartu(kartu_cpu, dek, indeks_dibuang)

