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
    # TODO
    raise NotImplementedError


def tukar_kartu_cpu(kartu_pemain: KartuPemain, komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPemain, Dek]:
    """Penukaran otomatis oleh CPU.

    Merangkai evaluasi_hand, tentukan_jumlah_tukar, pilih_kartu_untuk_dibuang,
    dan tukar_kartu. Jika tidak ada kartu yang perlu ditukar, kartu dikembalikan
    apa adanya (CPU memilih Stand).

    Returns:
        Tuple (pribadi_baru, dek_sisa).
    """
    # TODO
    raise NotImplementedError
