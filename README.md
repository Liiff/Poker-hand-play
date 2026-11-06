# PRD Game Poker Texas Hold'em CLI

Nov 6, 2026 · @liff

## Ringkasan

Game ini adalah poker Texas Hold'em di terminal (CLI) berbasis Python: satu pemain manusia melawan 3 bot, dengan satu bandar yang mengatur pembagian kartu dan jalannya ronde. Project ini adalah tugas UTS, dikerjakan 6 anggota, ditulis dengan fungsi dan struktur data bawaan Python (list, dict, tuple) tanpa OOP.

Tujuan produk: permainan satu sesi yang bisa dimainkan dari awal sampai ada pemenang, dengan aturan Texas Hold'em yang benar dan kode yang ringkas supaya mudah dijelaskan saat presentasi.

## Tujuan dan Batasan

Project dianggap selesai bila game bisa dimainkan satu sesi penuh tanpa error dan memenuhi ketentuan UTS.

**Tujuan**

- Menerapkan pemrograman terstruktur Python: fungsi, percabangan, perulangan, list, dict.
- Menjalankan aturan Texas Hold'em dengan benar: 4 tahap taruhan dan penentuan pemenang.
- Bot mengambil keputusan sendiri (fold, call, raise) berdasarkan kekuatan kartunya.

**Batasan**

- Bahasa Python, tanpa class atau OOP.
- Antarmuka terminal (CLI), tanpa GUI.
- Tim 6 anggota; tiap anggota memegang bagian fungsi sendiri.
- Materi yang dipakai maksimal sampai Bab 3 sesuai ketentuan dosen.
- Penilaian: efisiensi kode (jumlah baris dibanding buatan dosen), kesesuaian dengan modul, dan pemahaman saat presentasi.

**Di luar cakupan**

- Multiplayer online, GUI, penyimpanan ke database, dan turnamen banyak meja.

## Aturan Permainan

Setiap pemain menerima 2 kartu pribadi, lalu 5 kartu bersama dibuka bertahap; pemenang adalah pemegang kombinasi 5 kartu terbaik dari 7 kartu yang tersedia. Angka chip dan blind di bawah adalah nilai awal yang bisa diubah tim.

**Peserta**

- 1 pemain manusia dan 3 bot, masing-masing mulai dengan 1000 chip.
- 1 bandar yang mengocok dan membagi kartu, membuka kartu bersama, mengelola pot, dan menentukan pemenang. Bandar tidak bertaruh (asumsi, lihat Pertanyaan Terbuka).

**Alur satu ronde**

1. Small blind 10 dan big blind 20 dipasang; posisi blind berputar tiap ronde.
2. Pre-flop: tiap pemain menerima 2 kartu, putaran taruhan pertama.
3. Flop: 3 kartu bersama dibuka, putaran taruhan kedua.
4. Turn: kartu bersama ke-4 dibuka, putaran taruhan ketiga.
5. River: kartu bersama ke-5 dibuka, putaran taruhan keempat.
6. Showdown: sisa pemain membuka kartu, pemenang mengambil pot.

**Aksi pemain**: fold, check, call, raise, all-in. Pemain yang chip-nya habis keluar dari permainan.

**Game berakhir** saat chip pemain manusia habis, atau saat ketiga bot kehabisan chip.

**Peringkat kombinasi (tertinggi ke terendah)**

| Peringkat | Kombinasi | Contoh |
| --- | --- | --- |
| 1 | Royal Flush | A K Q J 10 satu jenis |
| 2 | Straight Flush | 5 kartu berurutan satu jenis |
| 3 | Four of a Kind | 4 kartu angka sama |
| 4 | Full House | Three of a kind + sepasang |
| 5 | Flush | 5 kartu satu jenis |
| 6 | Straight | 5 kartu berurutan |
| 7 | Three of a Kind | 3 kartu angka sama |
| 8 | Two Pair | 2 pasang angka sama |
| 9 | One Pair | 1 pasang angka sama |
| 10 | High Card | Kartu tertinggi |

Seri diselesaikan dengan kartu kicker, dan pot dibagi rata bila tetap sama.

## Kebutuhan Fungsional

MVP berisi 12 fitur inti yang membuat satu sesi permainan penuh bisa dimainkan; 4 fitur tambahan dikerjakan bila waktu cukup.

| ID | Fitur | Prioritas |
| --- | --- | --- |
| F1 | Menu utama: mulai game, lihat aturan, keluar | MVP |
| F2 | Input nama pemain dan penetapan chip awal | MVP |
| F3 | Membuat dan mengocok dek 52 kartu | MVP |
| F4 | Membagi 2 kartu ke tiap pemain; kartu bot disembunyikan | MVP |
| F5 | Membuka flop, turn, dan river | MVP |
| F6 | Putaran taruhan per giliran dengan validasi input (fold, check, call, raise, all-in) | MVP |
| F7 | Keputusan bot berdasarkan kekuatan kartu dan aturan sederhana | MVP |
| F8 | Evaluasi kombinasi terbaik 5 kartu dari 7 | MVP |
| F9 | Showdown, penentuan pemenang, pembagian pot (termasuk seri) | MVP |
| F10 | Blind berputar tiap ronde | MVP |
| F11 | Tampilan meja: pot, chip tiap pemain, kartu bersama, kartu pemain | MVP |
| F12 | Ronde berikutnya sampai game over, lalu opsi main lagi | MVP |
| F13 | Side pot saat ada pemain all-in | Tambahan |
| F14 | Tingkat kesulitan bot (mudah, sedang) | Tambahan |
| F15 | Ringkasan akhir game: jumlah ronde dan chip akhir | Tambahan |
| F16 | Tampilan berwarna memakai library tambahan | Tambahan |

## Kebutuhan Non-Fungsional

Kode harus ringkas dan mudah dijelaskan, karena efisiensi baris dan pemahaman anggota ikut dinilai.

- **Efisiensi**: tidak ada kode duplikat; logika yang berulang dijadikan fungsi.
- **Keterbacaan**: nama fungsi dan variabel dalam satu bahasa dan satu gaya (snake\_case), setiap fungsi punya komentar satu baris.
- **Ketahanan**: input salah (huruf, angka di luar batas, taruhan melebihi chip) ditolak dan diminta ulang, program tidak berhenti.
- **Kemudahan pakai**: tiap giliran menampilkan pilihan aksi yang valid dan ringkasan meja.
- **Portabilitas**: jalan di terminal Windows, Linux, dan macOS dengan Python 3.
- **Modularitas**: tiap anggota bisa menguji fungsinya sendiri tanpa menjalankan seluruh game.

## Alur Permainan dan Struktur Program

&#91;embedded content: alur game · 7 langkah, 1 keputusan\]

Setiap kotak adalah satu fungsi utama yang dipanggil dari main(); `mainkan_ronde` memanggil fungsi kartu, taruhan, bot, dan evaluasi secara berurutan.

**Struktur data (tanpa OOP)**

- Kartu: tuple `(nilai, jenis)`, misalnya `(14, 'S')` untuk As sekop.
- Dek dan tangan: list berisi tuple kartu.
- Pemain: satu dict per pemain berisi nama, chip, tangan, taruhan, dan status; semua pemain ada dalam satu list.
- Status meja: satu dict berisi pot, kartu bersama, tahap, dan posisi dealer, dikirim sebagai argumen antar fungsi.

## Desain Tampilan CLI

Gaya tampilan belum diputuskan; semua keluaran layar dikumpulkan di fungsi tampilan terpisah sehingga pilihan bisa diganti tanpa mengubah logika game.

| Opsi | Kelebihan | Kekurangan |
| --- | --- | --- |
| Teks biasa (print) | Tanpa instalasi, kode lebih pendek, sesuai materi kelas | Tampilan sederhana, kartu kurang menarik |
| Library rich | Tabel, warna, dan panel; tampilan lebih menarik | Perlu pip install, menambah baris kode, di luar materi kelas |

Tata letak meja yang dipakai di kedua opsi:

```
=============== TEXAS HOLD'EM ===============
Ronde 3 | Tahap: FLOP | Pot: 120
Kartu bersama : [A♠] [7♥] [K♦] [ ?] [ ?]
---------------------------------------------
Bot 1 : 940 chip | Bot 2 : 980 chip | Bot 3 : FOLD
Kamu  : 960 chip | Kartumu : [Q♣] [J♣]
---------------------------------------------
Aksi: (1) Fold (2) Call 20 (3) Raise (4) All-in
```

## Pembagian Tugas

Enam anggota memegang satu kelompok fungsi masing-masing; ganti label "Anggota" dengan nama tim. Anggota 2 memegang bagian tersulit, jadi sebaiknya dibantu saat pengujian.

| Anggota | Peran | Fungsi utama |
| --- | --- | --- |
| Anggota 1 | Kartu dan dek | buat\_dek, kocok\_dek, bagi\_kartu |
| Anggota 2 | Evaluasi kombinasi | nilai\_tangan, cari\_tangan\_terbaik, bandingkan\_tangan |
| Anggota 3 | Taruhan dan pot | pasang\_blind, putaran\_taruhan, kelola\_pot, bagi\_pot |
| Anggota 4 | Keputusan bot | hitung\_kekuatan\_kartu, keputusan\_bot |
| Anggota 5 | Tampilan dan input | tampil\_menu, tampil\_meja, minta\_aksi, validasi\_input |
| Anggota 6 | Alur utama dan dokumentasi | main, mainkan\_ronde, cek\_game\_over, pengujian, bahan presentasi |

## Timeline

&#91;embedded content: jadwal · 5 tahap, 1 target selesai\]

Jadwal mengasumsikan waktu pengerjaan 1 minggu mulai 6 Nov; bila tenggat berbeda, tanggalnya perlu disesuaikan.

## Risiko dan Pertanyaan Terbuka

Risiko terbesar ada di evaluasi kombinasi kartu dan penggabungan fungsi enam anggota.

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Evaluasi kombinasi salah (straight A-2-3-4-5, seri, kicker) | Pemenang keliru | Uji dengan daftar tangan contoh sebelum digabung |
| Format data kartu berbeda antar anggota | Fungsi gagal saat digabung | Sepakati satu format kartu di awal, tulis di dokumen |
| Kode melebihi jumlah baris yang efisien | Nilai efisiensi turun | Gabungkan logika yang berulang, hindari fungsi yang hanya dipakai sekali |
| Anggota tidak paham bagian orang lain | Sulit menjawab saat presentasi | Tiap anggota membaca dan menjelaskan satu alur utuh sebelum presentasi |
| Bot jadi terlalu lemah atau terlalu agresif | Game kurang menarik | Mulai dari aturan sederhana, atur ulang batas angka setelah uji main |

**Pertanyaan terbuka**

- [ ] Peran bandar: hanya mengatur kartu dan pot (asumsi dokumen ini), atau juga lawan bertaruh?
- [ ] Tampilan: teks biasa atau library rich?
- [ ] Apakah dosen mengizinkan modul bawaan seperti random dan fungsi buatan sendiri, mengingat batas materi sampai Bab 3?
- [ ] Berapa tenggat pengumpulan dan tanggal presentasi?
- [ ] Chip awal 1000, small blind 10, big blind 20: dipakai atau diubah?
- [ ] Side pot masuk MVP atau tetap fitur tambahan?
