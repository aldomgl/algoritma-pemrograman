x = 1
z = 31

total_sewa = 0
jumlah_transaksi = 0

persen_diskon = 5 + x
batas_diskon = 300000 + z * 1000

print(f"X = {x}, Z = {z} | Diskon: {persen_diskon}% | Batas: Rp{batas_diskon}")
print("\n=== Daftar Pilihan Kendaraan ===")
print("1. Sepeda      - Rp20.000/hari")
print("2. Motor Matic - Rp75.000/hari")
print("3. Motor Sport - Rp100.000/hari")
print("4. Mobil       - Rp300.000/hari")
print("0. Selesai")
print("================================")

while True:
    pilihan = int(input("\nPilih kendaraan: "))
    
    if pilihan == 0:
        break
    elif pilihan == 1:
        harga = 20000
    elif pilihan == 2:
        harga = 75000
    elif pilihan == 3:
        harga = 100000
    elif pilihan == 4:
        harga = 300000
    else:
        print("Pilihan tidak valid! Silakan masukkan kode 0-4.")
        continue

    lama_sewa = int(input("Lama sewa (hari): "))
    if lama_sewa < 1:
        print("Lama sewa minimal 1 hari! Transaksi dibatalkan.")
        continue

    subtotal = harga * lama_sewa
    total_sewa += subtotal
    jumlah_transaksi += 1
    print(f"Subtotal: Rp{subtotal}")

if total_sewa >= batas_diskon:
    diskon = total_sewa * persen_diskon // 100
else:
    diskon = 0

total_bayar = total_sewa - diskon

print("\n=== Nota Penyewaan ===")
print(f"Jumlah transaksi: {jumlah_transaksi}")
print(f"Total sebelum diskon: Rp{total_sewa}")
print(f"Diskon: Rp{diskon}")
print(f"Total bayar: Rp{total_bayar}")
print("Program selesai.")