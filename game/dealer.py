"""Penukaran kartu: oleh pemain (validasi + penggantian) dan oleh bandar (otomatis).

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- TIDAK boleh mengubah argumen aslinya. Kembalikan list baru.
- Indeks kartu selalu dimulai dari 0 (kartu ke-1 = indeks 0).
"""

from game.tipe import Dek, Hand


def validasi_pilihan_tukar(teks: str) -> list[int] | None:
    """Periksa input pemain untuk memilih kartu yang ditukar.

    Valid jika: 1 atau 2 nomor, berupa angka, tidak ada yang sama, dan berada
    di rentang 1-5. Contoh valid: "1 4". Contoh tidak valid: "", "1 2 3", "2 2",
    "0", "6", "a".

    Args:
        teks: Teks mentah yang diketik pemain, nomor dipisah spasi.

    Returns:
        List indeks (mulai dari 0) terurut, contoh "1 4" -> [0, 3].
        None jika input tidak valid.
    """
    raise NotImplementedError("validasi_pilihan_tukar belum dikerjakan")


def tukar_kartu(hand: Hand, dek: Dek, indeks: list[int]) -> tuple[Hand, Dek]:
    """Ganti kartu pada indeks tertentu dengan kartu teratas dari dek.

    Args:
        hand: Hand lama. Tidak boleh diubah.
        dek: Dek sisa. Tidak boleh diubah.
        indeks: Indeks kartu yang diganti (mulai dari 0).

    Returns:
        Tuple (hand_baru, dek_sisa). Posisi kartu yang tidak diganti tetap.
    """
    raise NotImplementedError("tukar_kartu belum dikerjakan")


def tentukan_jumlah_tukar(ranking: int) -> int:
    """Tentukan berapa kartu yang ditukar bandar berdasarkan ranking hand-nya.

    Tabel (docs/GAME_DESIGN.md bagian 5):
    High Card (0) -> 2, One Pair (1) -> 2, Two Pair (2) -> 1,
    Three of a Kind (3) -> 2, Straight ke atas (4-9) -> 0.

    Returns:
        0, 1, atau 2.
    """
    raise NotImplementedError("jumlah_kartu_ditukar belum dikerjakan")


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
