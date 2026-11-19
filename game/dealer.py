"""Penukaran kartu: oleh pemain (validasi + penggantian) dan oleh bandar (otomatis).

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
- Indeks kartu selalu dimulai dari 0 (kartu ke-1 = indeks 0).
"""

from game.tipe import Dek, Hand


def validasi_pilihan_tukar(teks: str) -> list[int] | None:
  
    bagian = teks.split()

    if not 1 <= len(bagian) <= 2:
        return None

    if not all(b.isascii() and b.isdigit() for b in bagian):
        return None

    nomor = [int(b) for b in bagian]

    if any(not 1 <= n <= 5 for n in nomor):
        return None

    if len(set(nomor)) != len(nomor):
        return None

    return sorted(n - 1 for n in nomor)


def tukar_kartu(hand: Hand, dek: Dek, indeks: list[int]) -> tuple[Hand, Dek]:
    if len(set(indeks)) != len(indeks):
        raise ValueError("indeks tidak boleh kembar")
    if any(not 0 <= i < len(hand) for i in indeks):
        raise ValueError("indeks di luar rentang hand")
    if len(dek) < len(indeks):
        raise ValueError("kartu di dek tidak cukup")

    kartu_baru = dek[: len(indeks)]
    dek_sisa = list(dek[len(indeks):])

    hand_baru = list(hand)
    for urutan in range(len(indeks)):
        posisi = indeks[urutan]
        hand_baru[posisi] = kartu_baru[urutan]

    return hand_baru, dek_sisa



def tentukan_jumlah_tukar(ranking: int) -> int:
    if not 0 <= ranking <= 9:
        raise ValueError(f"ranking harus 0-9, bukan {ranking}")

    if ranking in (0, 1, 3):  
        return 2
    if ranking == 2:           
        return 1
    return 0      


def pilih_kartu_untuk_dibuang(hand: Hand, jumlah_kartu: int) -> list[int]:
    """Pilih kartu yang dibuang bandar: kartu tunggal terendah, bukan pembentuk kombo.

    Args:
        hand: Hand bandar.
        jumlah: Jumlah kartu yang akan dibuang (hasil jumlah_kartu_ditukar).

    Returns:
        List indeks (mulai dari 0) kartu yang dibuang. Kartu yang ikut membentuk
        pair, three, atau four of a kind tidak boleh dipilih.
    """
    raise NotImplementedError("pilih_kartu_dibuang belum dikerjakan")


def tukar_kartu_bandar(hand: Hand, dek: Dek) -> tuple[Hand, Dek]:
    """Penukaran otomatis oleh bandar.

    Merangkai evaluasi_hand, jumlah_kartu_ditukar, pilih_kartu_dibuang,
    dan tukar_kartu. Jika jumlah yang ditukar 0, hand dikembalikan apa adanya.

    Returns:
        Tuple (hand_baru, dek_sisa).
    """
    raise NotImplementedError("bandar_tukar belum dikerjakan")
