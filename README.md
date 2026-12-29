# Poker Hand Play

Game kartu berbasis terminal (CLI) berbahasa Python bergaya poker sederhana. Pemain melawan CPU selama maksimal 3 ronde, dengan 3 kartu komunitas dari bandar dan 2 kartu pribadi untuk tiap pihak.

> Project UTS mata kuliah **Pemrograman Berorientasi Objek**

## Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1 | Mukhalif Safra Aditya | C030325034 |
| 2 | Ryan Ramadhan Putra | C030325100 |
| 3 | Muhammad Haikal Al Musyafar | C030325077 |
| 4 | Muhammad Rayhan Noor | C030325087 |
| 5 | Muhammad Badali Al Amin | C030325072 |
| 6 | Muhammad Irfan | C030325026 |

## Fitur

- Dek standar 52 kartu yang dikocok setiap ronde
- Penukaran kartu pemain (kartu pertama, kedua, atau keduanya)
- CPU menukar kartu otomatis sesuai kekuatan hand-nya
- Evaluasi kombo otomatis dan penentuan pemenang tiap ronde
- Sistem skor dan opsi main lagi

## Aturan Bermain

1. Bandar membagikan 3 kartu komunitas (terbuka). Pemain dan CPU masing-masing mendapat 2 kartu pribadi.
2. Hand yang dinilai = 2 kartu pribadi + 3 kartu komunitas (5 kartu).
3. Pemain boleh **Tetap** atau **Tukar Kartu** satu kali. Setelah itu CPU menentukan sendiri apakah menukar.
4. Semua kartu dibuka, hand dibandingkan, dan pemenang ronde mendapat 1 poin (seri tidak menambah skor).
5. Game selesai jika ada yang mencapai **2 poin** atau **3 ronde** sudah dimainkan.

### Peringkat Kombo (tinggi ke rendah)

| Ranking | Kombo | Catatan |
|---------|-------|---------|
| 4 | Flush | 5 kartu satu suit (termasuk Straight Flush dan Royal Flush) |
| 3 | Straight | 5 kartu berurutan, A-2-3-4-5 sah |
| 2 | Two Pair | termasuk Full House dan Four of a Kind |
| 1 | Pair | termasuk Three of a Kind |
| 0 | High Card | kartu tertinggi |

### Strategi CPU

| Hand CPU | Kartu yang ditukar |
|----------|--------------------|
| High Card / Pair | 2 |
| Two Pair | 1 |
| Straight / Flush | 0 |

CPU membuang kartu tunggal (tidak berpasangan) dengan nilai terendah.

## Struktur Project

```
.
├── main.py          # alur permainan dan tampilan terminal
├── menu.py          # menu biodata, panduan, aturan
└── game/
    ├── tipe.py      # alias tipe data
    ├── deck.py      # buat, kocok, dan bagi dek
    ├── dealer.py    # penukaran kartu pemain dan CPU
    ├── evaluator.py # evaluasi kombo hand
    └── rounds.py    # perbandingan hand, skor, akhir game
```

## Pemanfaatan AI

Project ini dikembangkan dengan bantuan AI:

| No | Tools AI |
|----|----------|
| 1 | Claude |
| 2 | ChatGPT |

## Repository

https://github.com/Liiff/Poker-Hand-Play
