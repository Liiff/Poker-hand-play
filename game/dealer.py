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
    """Ganti kartu pada indeks tertentu dengan kartu teratas dari dek.

    Args:
        hand: Hand lama. Tidak boleh diubah.
        dek: Dek sisa. Tidak boleh diubah.
        indeks: Indeks kartu yang diganti (mulai dari 0).

    Returns:
        Tuple (hand_baru, dek_sisa). Posisi kartu yang tidak diganti tetap.
    """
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
    """Tentukan berapa kartu yang ditukar bandar berdasarkan ranking hand-nya.

    Tabel (docs/GAME_DESIGN.md bagian 5):
    High Card (0) -> 2, One Pair (1) -> 2, Two Pair (2) -> 1,
    Three of a Kind (3) -> 2, Straight ke atas (4-9) -> 0.

    Returns:
        0, 1, atau 2.
    """
    if not 0 <= ranking <= 9:
        raise ValueError(f"ranking harus 0-9, bukan {ranking}")

    if ranking in (0, 1, 3):   
        return 2
    if ranking == 2:          
        return 1
    return 0                  