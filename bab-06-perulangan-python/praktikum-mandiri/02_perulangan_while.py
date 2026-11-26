x = 1
angka = 1
jumlah_tampil = 0

angka_lewati = x + 2
angka_berhenti = x + 11

print(f"X = {x}")
print(f"Angka dilewati: {angka_lewati}")
print(f"Angka berhenti: {angka_berhenti}\n")

while True:
    if angka == angka_berhenti:
        break
    
    if angka == angka_lewati:
        angka += 1
        continue
    
    if angka < angka_berhenti - 1:
        print(angka, end=", ")
    else:
        print(angka)
        
    jumlah_tampil += 1
    angka += 1

print(f"\nJumlah bilangan: {jumlah_tampil}")
print("Program selesai.")