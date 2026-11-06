# Git Workflow

Aturan penggunaan Git untuk project tim ini: branch, pesan commit, dan Pull Request.

## 1. Struktur Branch

Tim memakai alur sederhana: satu branch utama (`main`) dan branch kerja yang dibuat per tugas.

| Branch | Fungsi |
|---|---|
| `main` | Kode stabil, selalu bisa dijalankan. **Jangan commit langsung ke sini.** |
| `feature/<nama>` | Pengembangan fitur baru |
| `fix/<nama>` | Perbaikan bug |
| `docs/<nama>` | Perubahan dokumentasi saja |
| `refactor/<nama>` | Merapikan kode tanpa mengubah perilaku |

### Aturan penamaan branch

- Huruf kecil, kata dipisah tanda hubung (`-`), tanpa spasi.
- Singkat tapi jelas menggambarkan isi.
- Menggunakan bahasa inggris
- Contoh:
  - `feature/card-deck`
  - `feature/card-shuffle`
  - `fix/betting-calculation`
  - `docs/game-rules`
  - `docs/card-system`

## 2. Format Pesan Commit

Memakai [Conventional Commits](https://www.conventionalcommits.org/):

```
<tipe>: <deskripsi singkat>

[isi tambahan, opsional]
```

### Tipe commit

| Tipe | Kapan dipakai |
|---|---|
| `feat` | Menambah fitur baru |
| `fix` | Memperbaiki bug |
| `docs` | Perubahan dokumentasi |
| `style` | Perubahan format (spasi, titik koma), tanpa mengubah logika |
| `refactor` | Merapikan kode tanpa menambah fitur atau memperbaiki bug |
| `test` | Menambah atau memperbaiki test |

### Aturan penulisan

- Tulis dalam bentuk perintah/aksi: "tambah", "perbaiki", "hapus".
- Satu commit untuk satu perubahan logis. Jangan campur banyak hal sekaligus.
- Gunakan bahasa indonesia

### Contoh

```
feat: tambah sistem inventaris pemain
fix: perbaiki error saat input kosong
docs: perbarui panduan instalasi
refactor: pisahkan logika skor ke modul sendiri
```

## 3. Alur Kerja Harian

```bash
# 1. Ambil kode terbaru
git checkout main
git pull origin main

# 2. Buat branch baru dari main
git checkout -b feature/nama-fitur

# 3. Kerjakan, lalu commit secara berkala
git add .
git commit -m "feat: tambah fitur X"

# 4. Push branch ke remote
git push -u origin feature/nama-fitur

# 5. Buka Pull Request ke main lewat GitHub
```

Kalau `main` sudah berubah saat kamu masih mengerjakan, ambil perubahan terbarunya dulu agar konflik dapat terdeteksi:

```bash
git checkout feature/nama-fitur
git pull origin main
```

## 4. Pull Request

Semua perubahan masuk ke `main` lewat Pull Request (PR).

### Sebelum membuka PR

- [ ] Branch sudah memakai kode `main` terbaru
- [ ] Kode berjalan tanpa error di komputer sendiri
- [ ] Pesan commit sesuai format
- [ ] Tidak ada file yang tidak perlu (file sementara, `.env`, `__pycache__`, dst)

### Isi PR

- **Judul:** mengikuti format commit, misalnya `feat: tambah sistem inventaris`.
- **Deskripsi:** jelaskan apa yang berubah

### Setelah PR dibuat

- Boleh langsung di-merge sendiri jika perubahan kecil dan sudah dicek.
- Setelah merge, hapus branch yang sudah selesai.

## 5. Aturan Penting

1. **Jangan push langsung ke `main`.** Pastikan lewat PR.
2. **Jangan `git push --force` ke `main`.** Force push hanya boleh di branch pribadimu sendiri.
3. **Satu branch untuk satu tugas.** Jangan menumpuk banyak fitur dalam satu branch.
4. **Commit kecil dan sering** lebih baik daripada satu commit besar di akhir.
5. **Jangan commit data sensitif** seperti password, token, atau API key. Gunakan `.env` dan masukkan ke `.gitignore`.
6. **Selesaikan konflik dengan teliti.** Kalau ragu, tanya orang yang terakhir mengubah file tersebut.

## 6. Pengaturan Repository yang Disarankan

Di GitHub: **Settings > Branches > Add branch ruleset** untuk `main`:

- Aktifkan **Require a pull request before merging**.
- Biarkan jumlah approval wajib di **0** (sesuai aturan tim saat ini).
- Aktifkan **Automatically delete head branches** agar branch lama terhapus setelah merge.