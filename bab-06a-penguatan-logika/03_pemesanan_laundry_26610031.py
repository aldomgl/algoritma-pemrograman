# Nama file: 03_pemesanan_laundry_26610031.py

jumlah_total = 0
total = 0

print("=== SISTEM PEMESANAN LAUNDRY ===")
print("________________________________")
print("1. Cuci Kering - Rp5000/kg")
print("2. Cuci Setrika - Rp8000/kg")
print("3. Express - Rp12000/kg")
print("0. Selesai")
print("________________________________")
while True:
    kode = int(input("Pilih layanan: "))

    if kode == 0:
        break
    elif kode == 1:
        harga = 5000
    elif kode == 2:
        harga = 8000
    elif kode == 3:
        harga = 12000
    else:
        print("Kode layanan tidak valid!")
        continue

    berat = int(input("Berat cucian (kg): "))
    if berat < 1:
        print("Berat cucian minimal 1 kg!")
        continue

    subtotal = harga * berat
    jumlah_total += berat
    total += subtotal
    print(f"Subtotal: Rp{subtotal}")

if total >= 100000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon

print("\n=== NOTA PEMBAYARAN ===")
print("_________________________")
print(f"Total berat: {jumlah_total} kg")
print(f"Total biaya: Rp{total}")
print(f"Diskon: Rp{diskon}")
print(f"Total bayar: Rp{total_bayar}")
print("Program selesai.")
print("_________________________")