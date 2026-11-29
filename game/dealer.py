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
    kartu_baru = list(kartu_pemain)
    dek_sisa = list(dek)

    for i in indeks:
        kartu_baru[i] = dek_sisa.pop(0)

    return kartu_baru, dek_sisa



def tentukan_jumlah_tukar(ranking: int) -> int:
    """Tentukan berapa kartu pribadi yang ingin ditukar CPU berdasarkan ranking hand-nya.

    Tabel: High Card (0) -> 2, Pair (1) -> 2, Two Pair (2) -> 1,
    Three of a Kind (3), Straight (4), Flush (5) -> 0.

    Returns:
        0, 1, atau 2.
    """
    if ranking == 0 or ranking == 1:
        return 2
    elif ranking == 2:
        return 1
    else:
        return 0


def pilih_kartu_untuk_dibuang(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, jumlah: int) -> list[int]:
    """Pilih kartu pribadi yang dibuang CPU: yang tunggal dan terendah.

    Kartu pribadi yang nilainya sama dengan kartu lain di hand (pribadi atau
    komunitas) ikut membentuk pair/three, jadi tidak boleh dibuang.

    Args:
        pribadi: Kartu pribadi CPU.
        komunitas: Kartu komunitas yang dipegang bandar.
        jumlah: Jumlah kartu yang ingin dibuang (hasil tentukan_jumlah_tukar).

    Returns:
        List indeks kartu pribadi (mulai dari 0) yang dibuang, terurut. Bisa lebih
        pendek dari `jumlah`, atau kosong, jika kartu tunggalnya kurang.
    """
    jumlah_kartu_dibuang = max(0, jumlah)
    if jumlah_kartu_dibuang == 0:
        return []

    jumlah_kemunculan = {}
    for nilai, _ in kartu_pemain + komunitas:
        jumlah_kemunculan[nilai] = jumlah_kemunculan.get(nilai, 0) + 1

    kartu_tunggal = [
        (nilai, indeks)
        for indeks, (nilai, _) in enumerate(kartu_pemain)
        if jumlah_kemunculan[nilai] == 1
    ]
    kartu_tunggal.sort()
    indeks_dibuang = [indeks for _, indeks in kartu_tunggal[:jumlah_kartu_dibuang]]
    return sorted(indeks_dibuang)


def tukar_kartu_cpu(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPemain, Dek]:
    """Penukaran otomatis oleh CPU.

    Merangkai evaluasi_hand, tentukan_jumlah_tukar, pilih_kartu_untuk_dibuang,
    dan tukar_kartu. Jika tidak ada kartu yang perlu ditukar, kartu dikembalikan
    apa adanya (CPU memilih Stand).

    Returns:
        Tuple (pribadi_baru, dek_sisa).
    """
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