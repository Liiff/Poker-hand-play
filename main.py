import os

from game.dealer import tukar_kartu, tukar_kartu_cpu
from game.deck import bagi_kartu, buat_dek, kocok_dek
from game.evaluator import dapatkan_nama_kombo, evaluasi_hand
from game.rounds import MAKS_RONDE, bandingkan_hand, cek_game_selesai, pemenang_akhir, perbarui_skor
from game.tipe import Dek, Hand, Kartu, KartuKomunitas, KartuPribadi
from menu import tampilkan_biodata, tampilkan_panduan_bermain, tampilkan_aturan_bermain

JUMLAH_KARTU_KOMUNITAS = 3   
JUMLAH_KARTU_PEMAIN = 2            

GARIS = "=" * 32
NAMA_NILAI = {11: "J", 12: "Q", 13: "K", 14: "A"}
NAMA_PEMENANG = {"pemain": "ANDA", "cpu": "CPU", "seri": "SERI"}


def format_kartu(daftar_kartu: list[Kartu]) -> str:
    return " ".join(f"{NAMA_NILAI.get(nilai, nilai)}{suit} " for nilai, suit in daftar_kartu)


def nama_kombo(hand: Hand) -> str:
    return dapatkan_nama_kombo(evaluasi_hand(hand)[0])


def minta_pilihan(pesan: str, pilihan_valid: list[str]) -> str:
    while True:
        pilihan = input(f"\n{pesan} ").strip()
        if pilihan in pilihan_valid:
            return pilihan

        print("Pilihan tidak valid.")


def tampilkan_ronde(nomor_ronde: int, skor: tuple[int, int]) -> None:
    print(f"\n{GARIS}")
    print(f"RONDE {nomor_ronde}/{MAKS_RONDE}  Anda {skor[0]} - {skor[1]} CPU")
    print(f"{GARIS}")
  

def tampilkan_meja(kartu_komunitas: KartuKomunitas, kartu_pemain: KartuPribadi) -> None:
    print(f"\nBandar : {format_kartu(kartu_komunitas)}")
    print(f"CPU    : {("🃏 " * JUMLAH_KARTU_PEMAIN).strip() + ' Tertutup'}")
    print(f"Anda   : {format_kartu(kartu_pemain)}   ({nama_kombo(kartu_pemain + kartu_komunitas)})")
    

def tampilkan_kartu_akhir(kartu_komunitas: KartuKomunitas, kartu_pemain: KartuPribadi, kartu_cpu: KartuPribadi) -> None:
    """Buka semua kartu di akhir ronde, beserta kombo masing-masing."""
    print(f"\nBandar : {format_kartu(kartu_komunitas)}")
    print(f"Anda   : {format_kartu(kartu_pemain)}   ({nama_kombo(kartu_pemain + kartu_komunitas)})")
    print(f"CPU    : {format_kartu(kartu_cpu)}   ({nama_kombo(kartu_cpu + kartu_komunitas)})")


def giliran_pemain(kartu_pemain: KartuPribadi, kartu_komunitas: KartuKomunitas, dek: Dek) -> tuple[KartuPribadi, Dek]:
    daftar_indeks = {"1": [0], "2": [1], "3": [0, 1]}

    while True:
        tampilkan_meja(kartu_komunitas, kartu_pemain)
        print("\n[1] Tetap")
        print("[2] Tukar Kartu")

        if minta_pilihan("Pilih:", ["1", "2"]) == "1":
            return (kartu_pemain, dek)

        kartu_pertama = format_kartu([kartu_pemain[0]])
        kartu_kedua = format_kartu([kartu_pemain[1]])

        print(f"\n[1] {kartu_pertama}")
        print(f"[2] {kartu_kedua}")
        print("[3] Keduanya")
        print("[0] Kembali")

        pilihan = minta_pilihan("Tukar kartu:", ["0", "1", "2", "3"])

        if pilihan != "0":
            return tukar_kartu(kartu_pemain, dek, daftar_indeks[pilihan])


def mainkan_ronde(nomor_ronde: int, skor: tuple[int, int]) -> tuple[int, int]:
    dek = kocok_dek(buat_dek())
    kartu_komunitas, dek = bagi_kartu(dek, JUMLAH_KARTU_KOMUNITAS)
    kartu_pemain, dek = bagi_kartu(dek, JUMLAH_KARTU_PEMAIN)
    kartu_cpu, dek = bagi_kartu(dek, JUMLAH_KARTU_PEMAIN)

    tampilkan_ronde(nomor_ronde, skor)
    kartu_pemain, dek = giliran_pemain(kartu_pemain, kartu_komunitas, dek)

    jumlah_dek_awal = len(dek)
    kartu_cpu, dek = tukar_kartu_cpu(kartu_cpu, kartu_komunitas, dek)
    jumlah_ditukar = jumlah_dek_awal - len(dek)

    if jumlah_ditukar == 0:
        print("\nCPU memilih tetap")
    else:
        print(f"\nCPU menukar {jumlah_ditukar} kartu")

    pemenang = bandingkan_hand(
        evaluasi_hand(kartu_pemain + kartu_komunitas),
        evaluasi_hand(kartu_cpu + kartu_komunitas)
    )

    skor = perbarui_skor(*skor, pemenang)
    tampilkan_kartu_akhir(kartu_komunitas, kartu_pemain, kartu_cpu)
    print(f"\nPemenang ronde: {NAMA_PEMENANG[pemenang]}   (skor {skor[0]} - {skor[1]})")

    return skor


def mainkan_game() -> str:
    skor = (0, 0)
    ronde_dimainkan = 0

    while not cek_game_selesai(*skor, ronde_dimainkan):
        skor = mainkan_ronde(ronde_dimainkan + 1, skor)
        ronde_dimainkan += 1

        input("\nTekan enter untuk lanjut...")
        os.system('cls')

    print(f"\n{GARIS}")
    print(f"PERMAINAN SELESAI: Anda {skor[0]} - {skor[1]} CPU")
    print(f"Pemenang: {NAMA_PEMENANG[pemenang_akhir(*skor)]}")
    print(GARIS)
    print("[1] Main lagi")
    print("[0] Menu utama")
    
    return minta_pilihan("Pilih:", ["1", "0"])


def menu_utama() -> None:
    while True:
        os.system('cls')
        print(GARIS)
        print("POKER HAND PLAY".center(len(GARIS)))
        print(GARIS)
        print("[1] Mulai Game")
        print("[2] Panduan Bermain")
        print("[3] Aturan Bermain")
        print("[4] Informasi Pengembang")
        print("[0] Keluar")

        pilihan = minta_pilihan("Pilih:", ["1", "2", "3", "4", "0"])

        match pilihan:
            case "1":
                os.system('cls')
                while mainkan_game() == "1":
                    os.system('cls')
            case "2":
                tampilkan_panduan_bermain()
            case "3":
                tampilkan_aturan_bermain()
            case "4":
                tampilkan_biodata()
            case _:
                return


try:
    menu_utama()
except (KeyboardInterrupt, EOFError):
    print()

print("Terima kasih sudah bermain!")
