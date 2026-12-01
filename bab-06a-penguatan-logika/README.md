# Dokumentasi Pengujian Program (NPM: 26610031)

* **Nama File Latihan 1:** `01_rekap_penjualan_26610031.py`
* **Nama File Latihan 2:** `02_aplikasi_stok_26610031.py`
* **Nama File Latihan 3:** `03_pemesanan_laundry_26610031.py`
* **Nilai X (Digit Terakhir NPM):** `1`

---

## 1. Pengujian Latihan 1 – Program Rekap Penjualan
**Perhitungan Nilai X = 1:**
* Input penjualan hari ke-3: $110000 + 1000 \times 1 = 111000$

### Skenario 1: Jumlah data `0`
* **Input:** `0`
* **Output Terminal:**
```text
________________________________
=== PROGRAM REKAP PENJUALAN ===
________________________________
Jumlah hari: 0
Jumlah data harus lebih dari 0.
________________________________
Program selesai.
```

### Skenario 2: Jumlah data `3` dengan penjualan `100000`, `99999`, dan `111000`
* **Input:** `3`, `100000`, `99999`, `111000`
* **Output Terminal:**
```text
________________________________
=== PROGRAM REKAP PENJUALAN ===
________________________________
Jumlah hari: 3
Penjualan hari ke-1: 100000
Status: Target tercapai
Penjualan hari ke-2: 99999
Status: Belum Tercapai
Penjualan hari ke-3: 111000
Status: Target tercapai

=== HASIL REKAP ===
Total penjualan: Rp310999
Rata-rata: Rp103666.33
Tercapai: 2
Belum tercapai: 1
________________________________
Program selesai.
```
* **Kesimpulan:** Kedua penghitung (`jumlah_tercapai` dan `jumlah_belum`) berjalan akurat sesuai batas target Rp100.000.

---

## 2. Pengujian Latihan 2 – Aplikasi Stok Barang
**Perhitungan Nilai X = 1:**
* Input jumlah barang masuk pada uji pribadi: $10 + 1 = 11$

### Skenario 1: Uji validasi (menu `9`, nilai `0`, pengurangan melebihi stok)
* **Input:** `9`, `2`, `0`, `3`, `5`, `0`
* **Output Terminal:**
```text
=== APLIKASI STOK BARANG ===
____________________________
1. Cek stok
2. Barang masuk
3. Barang keluar
0. Keluar
____________________________
Pilih Menu: 9
Pilihan tidak tersedia.
Pilih Menu: 2
Jumlah barang: 0
Masukan harus lebih dari 0.
Pilih Menu: 3
Jumlah barang: 5
Stok tidak mencukupi.
Pilih Menu: 0

=== REKAP AKHIR ===
_____________________
Stok terakhir: 0 barang
Transaksi berhasil: 0
Program selesai.
_____________________
```

### Skenario 2: Uji pribadi (tambah `11`, kurangi `10`, cek stok, lalu keluar)
* **Input:** `2`, `11`, `3`, `10`, `1`, `0`
* **Output Terminal:**
```text
=== APLIKASI STOK BARANG ===
____________________________
1. Cek stok
2. Barang masuk
3. Barang keluar
0. Keluar
____________________________
Pilih Menu: 2
Jumlah barang: 11
Stok berhasil ditambahkan.
Pilih Menu: 3
Jumlah barang: 10
Barang berhasil dikeluarkan.
Pilih Menu: 1
Stok saat ini: 1 barang
Pilih Menu: 0

=== REKAP AKHIR ===
_____________________
Stok terakhir: 1 barang
Transaksi berhasil: 2
Program selesai.
_____________________
```
* **Kesimpulan:** Input tidak valid ditolak tanpa mengubah jumlah stok maupun jumlah transaksi berhasil.

---

## 3. Pengujian Latihan 3 – Mini Sistem Pemesanan Laundry
**Perhitungan Nilai X = 1:**
* Input jumlah/berat cucian pada uji pribadi: $1 + 1 = 2$

### Skenario 1: Pilih Cuci Kering, berat `1 kg` (tanpa diskon)
* **Input:** `1`, `1`, `0`
* **Output Terminal:**
```text
=== SISTEM PEMESANAN LAUNDRY ===
________________________________
1. Cuci Kering - Rp5000/kg
2. Cuci Setrika - Rp8000/kg
3. Express - Rp12000/kg
0. Selesai
________________________________
Pilih layanan: 1
Berat cucian (kg): 1
Subtotal: Rp5000
Pilih layanan: 0

=== NOTA PEMBAYARAN ===
_________________________
Total berat: 1 kg
Total biaya: Rp5000
Diskon: Rp0
Total bayar: Rp5000
Program selesai.
_________________________
```

### Skenario 2: Pilih Cuci Kering, berat `20 kg` (diskon 10%)
* **Input:** `1`, `20`, `0`
* **Output Terminal:**
```text
=== SISTEM PEMESANAN LAUNDRY ===
________________________________
1. Cuci Kering - Rp5000/kg
2. Cuci Setrika - Rp8000/kg
3. Express - Rp12000/kg
0. Selesai
________________________________
Pilih layanan: 1
Berat cucian (kg): 20
Subtotal: Rp100000
Pilih layanan: 0

=== NOTA PEMBAYARAN ===
_________________________
Total berat: 20 kg
Total biaya: Rp100000
Diskon: Rp10000
Total bayar: Rp90000
Program selesai.
_________________________
```

### Skenario 3: Uji validasi (kode `9`, berat `0`) & Uji pribadi (kode `1`, berat `2`)
* **Input:** `9`, `1`, `0`, `1`, `2`, `0`
* **Output Terminal:**
```text
=== SISTEM PEMESANAN LAUNDRY ===
________________________________
1. Cuci Kering - Rp5000/kg
2. Cuci Setrika - Rp8000/kg
3. Express - Rp12000/kg
0. Selesai
________________________________
Pilih layanan: 9
Kode layanan tidak valid!
Pilih layanan: 1
Berat cucian (kg): 0
Berat cucian minimal 1 kg!
Pilih layanan: 1
Berat cucian (kg): 2
Subtotal: Rp10000
Pilih layanan: 0

=== NOTA PEMBAYARAN ===
_________________________
Total berat: 2 kg
Total biaya: Rp10000
Diskon: Rp0
Total bayar: Rp10000
Program selesai.
_________________________
```
* **Kesimpulan:** Validasi kode layanan serta berat cucian berhasil mencegah penambahan nilai pada total biaya dan total berat.