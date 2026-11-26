# Praktikum Mandiri — Perulangan dan Percabangan

## Parameter Pengujian
* **X**: 1
* **Y**: 3
* **Z**: 31

---

## 1. Latihan 1 — Perulangan `for` (`01_perulangan_for.py`)

### Ringkasan Hasil
* **Bagian A (Urutan naik)**: Menampilkan bilangan `1` sampai `13` (sebanyak 13 bilangan).
* **Bagian B (Kelipatan 3)**: Menampilkan kelipatan 3 mulai dari `3` sampai `24` (sebanyak 8 bilangan).
* **Bagian C (Urutan mundur)**: Menampilkan bilangan mundur dari `13` sampai `1` (sebanyak 13 bilangan).

### Contoh Output Terminal
```text
X = 1, Y = 3

Bagian A: Urutan naik
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13

Bagian B: Kelipatan 3
3, 6, 9, 12, 15, 18, 21, 24

Bagian C: Urutan mundur
13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
```

---

## 2. Latihan 2 — Perulangan `while` (`02_perulangan_while.py`)

### Ringkasan Hasil
* **Angka dilewati (`X + 2`)**: `3` (menggunakan `continue` sehingga tidak ditampilkan dan tidak dihitung).
* **Angka berhenti (`X + 11`)**: `12` (menggunakan `break` sehingga perulangan berhenti sebelum angka `12` ditampilkan).
* **Jumlah bilangan ditampilkan**: `10` bilangan (`1, 2, 4, 5, 6, 7, 8, 9, 10, 11`).

### Contoh Output Terminal
```text
X = 1
Angka dilewati: 3
Angka berhenti: 12

1, 2, 4, 5, 6, 7, 8, 9, 10, 11

Jumlah bilangan: 10
Program selesai.
```

---

## 3. Latihan 3 — Mini Sistem Penyewaan Kendaraan (`03_mini_sistem_rental.py`)

### Parameter Sistem
* **Persentase Diskon (`5 + X`)**: `6%`
* **Batas Minimal Diskon (`300000 + Z * 1000`)**: `Rp331000`

### Pengujian 1: Total di Bawah Batas Diskon
* **Skenario**: Menyewa Sepeda (`1`) selama `2` hari (`Rp40000`) dan Motor Matic (`2`) selama `2` hari (`Rp150000`). Total sewa `Rp190000` (< `Rp331000`), sehingga diskon `Rp0`.

```text
X = 1, Z = 31 | Diskon: 6% | Batas: Rp331000

=== Daftar Pilihan Kendaraan ===
1. Sepeda      - Rp20.000/hari
2. Motor Matic - Rp75.000/hari
3. Motor Sport - Rp100.000/hari
4. Mobil       - Rp300.000/hari
0. Selesai
================================

Pilih kendaraan: 1
Lama sewa (hari): 2
Subtotal: Rp40000

Pilih kendaraan: 2
Lama sewa (hari): 2
Subtotal: Rp150000

Pilih kendaraan: 0

=== Nota Penyewaan ===
Jumlah transaksi: 2
Total sebelum diskon: Rp190000
Diskon: Rp0
Total bayar: Rp190000
Program selesai.
```

### Pengujian 2: Total Mencapai atau Melebihi Batas Diskon
* **Skenario**: Menyewa Motor Matic (`2`) selama `2` hari (`Rp150000`) dan Motor Sport (`3`) selama `2` hari (`Rp200000`). Total sewa `Rp350000` (>= `Rp331000`), sehingga mendapatkan diskon 6% sebesar `Rp21000`.

```text
X = 1, Z = 31 | Diskon: 6% | Batas: Rp331000

=== Daftar Pilihan Kendaraan ===
1. Sepeda      - Rp20.000/hari
2. Motor Matic - Rp75.000/hari
3. Motor Sport - Rp100.000/hari
4. Mobil       - Rp300.000/hari
0. Selesai
================================

Pilih kendaraan: 2
Lama sewa (hari): 2
Subtotal: Rp150000

Pilih kendaraan: 3
Lama sewa (hari): 2
Subtotal: Rp200000

Pilih kendaraan: 0

=== Nota Penyewaan ===
Jumlah transaksi: 2
Total sebelum diskon: Rp350000
Diskon: Rp21000
Total bayar: Rp329000
Program selesai.
```

### Pengujian 3: Input Kode Salah, Lama Sewa Nol, dan Pilihan `0`
* **Skenario**: Memasukkan kode kendaraan tidak valid (`5`), memasukkan lama sewa `0` pada kode `2` (Motor Matic), melanjutkan transaksi valid kode `4` (Mobil) selama `1` hari (`Rp300000`), lalu mengakhiri dengan `0`. Input tidak valid tidak menambah jumlah transaksi maupun total sewa.

```text
X = 1, Z = 31 | Diskon: 6% | Batas: Rp331000

=== Daftar Pilihan Kendaraan ===
1. Sepeda      - Rp20.000/hari
2. Motor Matic - Rp75.000/hari
3. Motor Sport - Rp100.000/hari
4. Mobil       - Rp300.000/hari
0. Selesai
================================

Pilih kendaraan: 5
Pilihan tidak valid! Silakan masukkan kode 0-4.

Pilih kendaraan: 2
Lama sewa (hari): 0
Lama sewa minimal 1 hari! Transaksi dibatalkan.

Pilih kendaraan: 4
Lama sewa (hari): 1
Subtotal: Rp300000

Pilih kendaraan: 0

=== Nota Penyewaan ===
Jumlah transaksi: 1
Total sebelum diskon: Rp300000
Diskon: Rp0
Total bayar: Rp300000
Program selesai.
```