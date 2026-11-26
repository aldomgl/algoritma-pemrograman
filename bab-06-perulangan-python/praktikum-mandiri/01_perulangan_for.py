x = 1
y = 3

print(f"X = {x}, Y = {y}")

# 1. Perulangan pertama: Urutan naik (1 sampai 12 + x -> 1 sampai 13)
print("\nBagian A: Urutan naik")
for i in range(1, 12 + x + 1):
    if i < 12 + x:
        print(i, end=", ")
    else:
        print(i)

# 2. Perulangan kedua: Kelipatan 3 mulai dari 3, sebanyak 5 + y (8 bilangan -> 3 sampai 24)
print("\nBagian B: Kelipatan 3")
batas_kelipatan = 3 * (5 + y)
for i in range(3, batas_kelipatan + 1, 3):
    if i < batas_kelipatan:
        print(i, end=", ")
    else:
        print(i)

# 3. Perulangan ketiga: Urutan mundur (12 + x sampai 1 -> 13 sampai 1)
print("\nBagian C: Urutan mundur")
for i in range(12 + x, 0, -1):
    if i > 1:
        print(i, end=", ")
    else:
        print(i)