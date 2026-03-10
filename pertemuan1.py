import numpy as np
import random

nilai= np.array([66,77,88,99])

print("Daftar hasil UAS Keamanan Informasi")
for n in nilai:
    print(n)
    
pilih_nilai=random.choice(nilai)
print("\nNilai kamu adalah:", pilih_nilai)


if pilih_nilai >=80:
    print("A")
elif pilih_nilai >=60 and pilih_nilai <80:
    print("B")
else :
    print("C")
    
    print("\n=== Statistik Nilai ===")
print("Rata-rata:", np.mean(nilai))
print("Nilai tertinggi:", np.max(nilai))
print("Nilai terendah:", np.min(nilai))
print("Standar deviasi:", np.std(nilai))
