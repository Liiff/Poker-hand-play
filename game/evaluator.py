"""Evaluasi hand: mengenali kombo dan menghasilkan nilai yang bisa dibandingkan.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- Hasil evaluasi_hand berupa tuple (ranking, [nilai_pembanding]) sehingga dua hasil
  bisa dibandingkan langsung dengan > dan ==.

Hanya ada 5 ranking:
4 Flush, 3 Straight, 2 Two Pair, 1 Pair, 0 High Card.

Kombinasi di luar daftar tidak ada. Hand yang secara fisik lebih kuat dihitung
sebagai ranking tertinggi yang masih memenuhi syarat:
- Straight Flush dan Royal Flush -> Flush
- Full House dan Four of a Kind -> Two Pair
- Three of a Kind -> Pair
"""

from game.tipe import Hand, HasilEvaluasi

NAMA_KOMBO = ["High Card", "Pair", "Two Pair", "Straight", "Flush"]


def kelompokkan_nilai_kartu(hand: Hand) -> tuple[list[int], list[int]]:
    """Hitung kemunculan tiap nilai kartu, urut dari kelompok terpenting.
    Contoh 9 9 A K 5 -> ([2, 1, 1, 1], [9, 14, 13, 5])."""

    frekuensi = {}
    for nilai, _ in hand:
        frekuensi[nilai] = frekuensi.get(nilai, 0) + 1

    kelompok = [(jumlah, nilai) for nilai, jumlah in frekuensi.items()]
    kelompok.sort(reverse=True)

    pola = [jumlah for jumlah, _ in kelompok]
    urut = [nilai for _, nilai in kelompok]

    return (pola, urut)


def cek_flush(hand: Hand) -> bool:
    """True jika kelima kartu bersuit sama."""

    return len(set(suit for _, suit in hand)) == 1


def cek_straight(hand: Hand) -> int | None:
    """Return nilai tertinggi straight, atau None jika bukan.
    A-2-3-4-5 sah dan dihitung terendah (tertinggi = 5)."""

    nilai_terurut = sorted(nilai for nilai, _ in hand)

    if len(set(nilai_terurut)) != len(nilai_terurut):
        return None
    if nilai_terurut == [2, 3, 4, 5, 14]:
        return 5
    if nilai_terurut[-1] - nilai_terurut[0] == 4:
        return nilai_terurut[-1]
    return None


def evaluasi_hand(hand: Hand) -> HasilEvaluasi:
    """Nilai hand menjadi (ranking, [nilai_pembanding]).
    Ranking: 4 Flush, 3 Straight, 2 Two Pair, 1 Pair, 0 High Card.
    Hasilnya bisa langsung dibandingkan dengan > dan ==."""

    pola, urut = kelompokkan_nilai_kartu(hand)
    flush = cek_flush(hand)
    straight = cek_straight(hand)

    if flush:
        nilai_terurut = sorted((nilai for nilai, _ in hand), reverse=True)
        return (4, nilai_terurut)

    if straight is not None:
        return (3, [straight])

    if pola[0] == 4 or (pola[0] >= 2 and pola[1] >= 2):
        return (2, urut)

    if pola[0] >= 2:
        return (1, urut)

    return (0, urut)


def dapatkan_nama_kombo(ranking: int) -> str:
    """Ubah ranking (0-4) menjadi nama kombo, misal 1 -> 'Pair'."""
    
    return NAMA_KOMBO[ranking]