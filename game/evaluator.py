"""Evaluasi hand: mengenali kombo dan menghasilkan nilai yang bisa dibandingkan.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- Hasil evaluasi_hand berupa tuple (ranking, [nilai_pembanding]) sehingga dua hasil
  bisa dibandingkan langsung dengan > dan ==.

Hanya ada 5 ranking:
4 Flush, 3 Straight, 2 Two Pair, 1 Pair, 0 High Card.

Kombinasi di luar daftar tidak ada. Hand yang secara fisik lebih kuat dihitung
sebagai ranking tertinggi yang masih memenuhi syarat:
- Full House dan Four of a Kind -> Three of a Kind
- Straight Flush dan Royal Flush -> Flush
"""

from game.tipe import Hand, HasilPenilaian

NAMA_KOMBO = ["High Card", "Pair", "Two Pair", "Straight", "Flush"]


def kelompokkan_nilai_kartu(hand: Hand) -> tuple[list[int], list[int]]:
    """Hitung kemunculan tiap nilai kartu, urut dari kelompok terpenting.

    Kelompok diurutkan berdasarkan (jumlah, nilai) dari besar ke kecil.

    Args:
        hand: 5 kartu.

    Returns:
        Tuple (pola, urut). pola = jumlah kemunculan tiap kelompok, urut = nilai
        tiap kelompok dengan urutan yang sama.
        Contoh hand 9 9 A K 5 -> ([2, 1, 1, 1], [9, 14, 13, 5]).
    """
    frekuensi = {}
    for nilai, _ in hand:
        frekuensi[nilai] = frekuensi.get(nilai, 0) + 1

    kelompok = [(jumlah, nilai) for nilai, jumlah in frekuensi.items()]
    kelompok.sort(reverse=True)

    pola = [jumlah for jumlah, _ in kelompok]
    urut = [nilai for _, nilai in kelompok]
    return pola, urut


def cek_flush(hand: Hand) -> bool:
    """Cek apakah kelima kartu memiliki suit yang sama.
    Returns:
        True jika semua suit sama, selain itu False.
    """
    return len(set(suit for _, suit in hand)) == 1


def cek_straight(hand: Hand) -> int | None:
    """Cek apakah kelima kartu berurutan.

    Aturan: A-2-3-4-5 sah dan dihitung Straight terendah (tertinggi = 5).
    Urutan tidak boleh memutar (Q-K-A-2-3 BUKAN straight).

    Returns:
        Nilai kartu tertinggi dari straight (10-J-Q-K-A -> 14, A-2-3-4-5 -> 5),
        atau None jika bukan straight.
    """
    sorted_value = sorted(nilai for nilai, _ in hand)

    if len(set(sorted_value)) !=  len(sorted_value):
        return None
    if sorted_value == [2, 3, 4, 5, 14]:
        return 5
    if sorted_value[-1] - sorted_value[0] == 4:
        return sorted_value[-1]
    return None


def evaluasi_hand(hand: Hand) -> HasilPenilaian:
    """Tentukan ranking hand dan nilai pembandingnya.

    Merangkai kelompokkan_nilai_kartu, cek_flush, dan cek_straight.

    Args:
        hand: 5 kartu (2 kartu pribadi + 3 kartu komunitas).

    Returns:
        (ranking, [nilai_pembanding]):
        - Flush (4)           -> 5 nilai urut besar ke kecil
        - Straight (3)        -> [nilai tertinggi]
        - Two Pair (2)        -> [pair besar, pair kecil, kicker]
        - Pair (1)            -> [pair, tiga kicker besar ke kecil]
        - High Card (0)       -> 5 nilai urut besar ke kecil
        Contoh 9 9 A K 5 -> (1, [9, 14, 13, 5]).
    """
    pola, urut = kelompokkan_nilai_kartu(hand)
    flush = cek_flush(hand)
    straight = cek_straight(hand)

    if flush:
        nilai = sorted((nilai for nilai, _ in hand), reverse=True)
        return (4, nilai)

    if straight is not None:
        return (3, [straight])

    if pola[0] == 4 or (pola[0] >= 2 and pola[1] >= 2):
        return (2, urut)

    if pola[0] >= 2:
        return (1, urut)

    return (0, urut)


def dapatkan_nama_kombo(ranking: int) -> str:
    """Ubah ranking menjadi teks untuk ditampilkan.

    Args:
        ranking: Angka 0-5.

    Returns:
        Nama kombo, contoh 1 -> "Pair", 5 -> "Flush".

    Raises:
        ValueError: Jika ranking di luar 0-5.
    """


    return NAMA_KOMBO[ranking]