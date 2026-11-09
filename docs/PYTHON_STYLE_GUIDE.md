# Standar Penulisan Python

Panduan singkat gaya penulisan kode Python untuk project tim ini, Ambil yang penting saja, supaya kode konsisten.

## 1. Format Dasar

- **Indentasi:** 4 spasi.
- **Baris kosong:**
  - 2 baris kosong antara fungsi/class di level atas.
  - 1 baris kosong antara method di dalam class.

## 2. Penamaan

| Jenis | Gaya | Contoh |
|---|---|---|
| Variabel, fungsi, method | `snake_case` | `total_harga`, `hitung_diskon()` |
| Class | `PascalCase` | `UserAccount` |
| Konstanta | `UPPER_SNAKE_CASE` | `MAX_RETRY = 3` |
| Modul / file | `snake_case` | `user_service.py` |
| Atribut/method internal | awalan `_` | `_cache` |

Aturan tambahan:
- Nama variabel harus deskriptif. Hindari `x`, `tmp`, `data2`, kecuali untuk loop singkat (`i`, `j`).
- Variabel yang berisi nilai boolean harus berawalan `is_`, `has_`, `can_` (contoh: `is_active = True`).


## 4. Spasi dalam Ekspresi

```python
# Benar
total = harga * jumlah
hasil = fungsi(a, b)
data = {"nama": "Budi", "umur": 20}

# Salah
total=harga*jumlah
hasil = fungsi( a,b )
data = { "nama" : "Budi" }
```

- Spasi di sekitar operator (`=`, `+`, `==`, `and`, dst).
- Tidak ada spasi sebelum `,` `:` `)` dan sesudah `(`.
- Argumen keyword **tanpa** spasi: `fungsi(nama="Budi")`.

## 5. Komentar dan Docstring

- Komentar menjelaskan **kenapa**, bukan **apa** yang sudah jelas dari kode.
- Komentar inline: minimal 2 spasi sebelum `#`, lalu 1 spasi setelahnya.
- Semua modul, class, dan fungsi publik wajib punya docstring (`"""..."""`).

```python
def hitung_diskon(harga: float, persen: float) -> float:
    """Hitung harga setelah diskon.

    Args:
        harga: Harga awal.
        persen: Besar diskon dalam persen (0-100).

    Returns:
        Harga setelah dipotong diskon.
    """
    return harga - (harga * persen / 100)
```

## 6. Type Hint

- Gunakan type hint pada parameter dan return value fungsi.
- Gunakan `Optional[...]` atau `X | None` untuk nilai yang boleh kosong.

```python
def cari_user(user_id: int) -> dict | None:
    ...
```

## 7. Praktik Pemrograman yang Dianjurkan

- Bandingkan dengan `None` memakai `is` / `is not`, bukan `==`.
- Cek boolean/kosong secara langsung:
  ```python
  if items:        # benar
  if len(items):   # hindari
  ```
- Jangan pakai mutable sebagai default argumen:
  ```python
  def tambah(item, daftar=None):
      if daftar is None:
          daftar = []
  ```
- Tangkap exception secara spesifik, jangan `except:` kosong:
  ```python
  try:
      ...
  except ValueError as e:
      ...
  ```
- Gunakan f-string untuk memformat teks: `f"Halo, {nama}"`.
- Gunakan `if __name__ == "__main__":` pada file yang bisa dijalankan langsung.
