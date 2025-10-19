import numpy as np

print("="*65)
print("   LAPORAN PERHITUNGAN VOLUME TETRAHEDRON DENGAN METODE DETERMINAN")
print("="*65)

# Input 3 vektor
a = list(map(float, input("\nMasukkan vektor a (pisahkan dengan spasi, contoh: 1 2 3): ").split()))
b = list(map(float, input("Masukkan vektor b (pisahkan dengan spasi, contoh: 4 5 6): ").split()))
c = list(map(float, input("Masukkan vektor c (pisahkan dengan spasi, contoh: 7 8 9): ").split()))

# Bentuk matriks
M = np.array([a, b, c])

# ===== Tahap 1: Tampilkan data =====
print("\n\n=================== DATA VEKTOR ===================")
print(f"a = ({a[0]}, {a[1]}, {a[2]})")
print(f"b = ({b[0]}, {b[1]}, {b[2]})")
print(f"c = ({c[0]}, {c[1]}, {c[2]})")

print("\nMatriks penyusun A:")
print(f"       | {a[0]:6.2f}  {a[1]:6.2f}  {a[2]:6.2f} |")
print(f"   A = | {b[0]:6.2f}  {b[1]:6.2f}  {b[2]:6.2f} |")
print(f"       | {c[0]:6.2f}  {c[1]:6.2f}  {c[2]:6.2f} |")

# ===== Tahap 2: Dapatkan koefisien baris pertama =====
print("\n=================== KOEFISIEN BARIS PERTAMA ===================")
for j in range(3):
    print(f"Koefisien a{j+1} = {a[j]:.2f}")

# ===== Tahap 3: Hitung minor untuk setiap koefisien =====
print("\n=================== MINOR UNTUK SETIAP KOEFISIEN ===================")
minors = []
for j in range(3):
    # Hilangkan baris pertama dan kolom ke-j
    submatrix = np.delete(np.delete(M, 0, axis=0), j, axis=1)
    minor_val = round(np.linalg.det(submatrix), 3)
    minors.append(minor_val)
    print(f"Minor M1{j+1}:")
    print(submatrix)
    print(f"Det(submatrix) = {minor_val}")
    print("-"*50)

# ===== Tahap 4: Hitung kofaktor (Cij = (-1)^(i+j) * Mij) =====
print("\n=================== KOFAKTOR UNTUK BARIS PERTAMA ===================")
cofactors = []
for j in range(3):
    sign = (-1)**(1 + (j+1))
    cof = sign * minors[j]
    cofactors.append(cof)
    print(f"Kofaktor C1{j+1} = (-1)^(1+{j+1}) × M1{j+1} = {sign} × {minors[j]} = {cof}")

# ===== Tahap 5: Hitung determinan secara manual =====
det_manual = sum(a[j] * cofactors[j] for j in range(3))
print("\n=================== PERHITUNGAN DETERMINAN ===================")
print("Rumus: det(A) = a1*C11 + a2*C12 + a3*C13")
print(f"det(A) = ({a[0]:.2f}×{cofactors[0]:.3f}) + ({a[1]:.2f}×{cofactors[1]:.3f}) + ({a[2]:.2f}×{cofactors[2]:.3f})")
print(f"det(A) = {det_manual:.3f}")

# ===== Tahap 6: Hitung Volume =====
volume = abs(det_manual) / 3

print("\n=================== HASIL AKHIR ===================")
print(f"Volume tetrahedron = (1/3) × |det(A)|")
print(f"                      = (1/3) × |{det_manual:.3f}|")
print(f"                      = {volume:.3f}")

print("\n=================== KESIMPULAN ===================")
print(f"Volume tetrahedron yang dibentuk oleh ketiga vektor tersebut adalah {volume:.3f} satuan volume.")
print("="*65)
