stok = 0
jumlah_transaksi = 0

print("=== APLIKASI STOK BARANG ===")
print("____________________________")
print("1. Cek stok")
print("2. Barang masuk")
print("3. Barang keluar")
print("0. Keluar")
print("____________________________")

while True:
    pilihan = int(input("Pilih Menu: "))

    if pilihan == 0:
        break
    elif pilihan == 1:
        print(f"Stok saat ini: {stok} barang")
    elif pilihan == 2:
        jumlah = int(input("Jumlah barang: "))
        if jumlah <=0:
            print("Masukan harus lebih dari 0.")
            continue
        stok += jumlah
        jumlah_transaksi += 1
        print("Stok berhasil ditambahkan.")
    elif pilihan == 3:
        jumlah = int(input("Jumlah barang: "))
        if jumlah <=0:
            print("Masukan harus lebih dari 0.")
            continue
        if jumlah > stok:
            print("Stok tidak mencukupi.")
            continue
        stok -= jumlah
        jumlah_transaksi += 1
        print("Barang berhasil dikeluarkan.")
    else:
        print("Pilihan tidak tersedia.")
        continue

print("\n=== REKAP AKHIR ===")
print("_____________________")
print(f"Stok terakhir: {stok} barang")
print(f"Transaksi berhasil: {jumlah_transaksi}")
print("Program selesai.")
print("_____________________")