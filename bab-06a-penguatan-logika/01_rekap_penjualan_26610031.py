print("________________________________")
print("=== PROGRAM REKAP PENJUALAN ===")
print("________________________________")
n = int(input("Jumlah hari: "))

if n <= 0:
  print("Jumlah data harus lebih dari 0.")

else:
 total_penjualan = 0
 jumlah_tercapai = 0
 jumlah_belum = 0

 for i in range(1, n + 1) :
  penjualan = int(input(f"Penjualan hari ke-{i}: "))
  total_penjualan += penjualan
  if penjualan >= 100000:
   print("Status: Target tercapai")
   jumlah_tercapai += 1
  else:
   print("Status: Belum Tercapai")
   jumlah_belum += 1

rata_rata = total_penjualan /n
print("\n=== HASIL REKAP ===")
print(f"Total penjualan: Rp{total_penjualan}")
print(f"Rata-rata: Rp{rata_rata:.2f}")
print(f"Tercapai: {jumlah_tercapai}")
print(f"Belum tercapai: {jumlah_belum}")


print("________________________________")
print("Program selesai.")   