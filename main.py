from game.dealer import tukar_kartu, tukar_kartu_cpu
from game.deck import bagi_kartu, buat_dek, kocok_dek
from game.evaluator import dapatkan_nama_kombo, evaluasi_hand
from game.rounds import bandingkan_hand, cek_game_selesai, pemenang_akhir, perbarui_skor
from game.tipe import Dek, Hand, Kartu, KartuKomunitas, KartuPemain

JUMLAH_KOMUNITAS = 3   
JUMLAH_KARTU_PEMAIN = 2    
MAKS_RONDE = 3        

GARIS = "=" * 32
NAMA_NILAI = {11: "J", 12: "Q", 13: "K", 14: "A"}
NAMA_PEMENANG = {"pemain": "ANDA", "cpu": "CPU", "seri": "SERI"}


def format_kartu(daftar_kartu: list[Kartu]) -> str:
    """Daftar kartu -> '[A♠] [K♥] [7♦]'. Nilai 11-14 ditulis J, Q, K, A (lihat NAMA_NILAI)."""
    return " ".join(f"{NAMA_NILAI.get(nilai, nilai)}{suit} " for nilai, suit in daftar_kartu)


def nama_kombo(hand: Hand) -> str:
    """Hand (5 kartu) -> nama kombo, contoh 'Pair'."""
    return dapatkan_nama_kombo(evaluasi_hand(hand)[0])


def minta_pilihan(pesan: str, pilihan_valid: list[str]) -> str:
    """Tanya pemain, ulangi sampai jawabannya salah satu dari `pilihan_valid`."""
    
    raise NotImplementedError


def tampilkan_ronde(nomor: int, skor: tuple[int, int]) -> None:
    """Nomor ronde beserta skor saat ini."""
    
    raise NotImplementedError


def tampilkan_meja(kartu_komunitas: KartuKomunitas, kartu_pemain: KartuPemain) -> None:
    print(f"\nBandar : {format_kartu(kartu_komunitas)}")
    print(f"CPU    : {("[??] " * JUMLAH_KARTU_PEMAIN).strip()}")
    print(f"Anda   : {format_kartu(kartu_pemain)}   ({nama_kombo(kartu_pemain + kartu_komunitas)})")
    

def tampilkan_kartu_akhir(kartu_komunitas: KartuKomunitas, kartu_pemain: KartuPemain, kartu_cpu: KartuPemain) -> None:
    """Buka semua kartu di akhir ronde, beserta kombo masing-masing."""
    print(f"\nBandar : {format_kartu(kartu_komunitas)}")
    print(f"Anda   : {format_kartu(kartu_pemain)}   ({nama_kombo(kartu_pemain + kartu_komunitas)})")
    print(f"CPU    : {format_kartu(kartu_cpu)}   ({nama_kombo(kartu_cpu + kartu_komunitas)})")

def giliran_pemain(kartu_pemain: KartuPemain, kartu_komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPemain, Dek]:
    """Pemain memilih Tetap atau Tukar Kartu. Mengembalikan (pribadi_baru, dek_sisa)."""
    
    raise NotImplementedError


def mainkan_ronde(nomor: int, skor: tuple[int, int]) -> tuple[int, int]:
    """Mainkan satu ronde penuh. Mengembalikan skor baru (skor_pemain, skor_cpu)."""
    
    raise NotImplementedError


def mainkan_game() -> str:
    """Mainkan satu game sampai selesai. Returns: "1" Main Lagi, "2" Keluar."""
    
    raise NotImplementedError


# ini biar PM, kalian member jgn menggatuk
try:
    pass
except (KeyboardInterrupt, EOFError):
    pass
