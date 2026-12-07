daftarPegawai = [
    {"nama": "Arief", "gaji": 11_000_000},
    {"nama": "Eko", "gaji": 10_000_000},
    {"nama": "Kurniawan", "gaji": 10_000_000},
    {"nama": "Budi", "gaji": 10_000_000},
    {"nama": "Raharjo", "gaji": 10_000_000}
]

gaji = [pegawai['gaji'] for pegawai in daftarPegawai]

# Cari angka sebaran nya 
rata_rata = sum(gaji) / len(gaji)

total_selisih_kuadrat = 0

for pegawai in daftarPegawai:
    selisih =  pegawai['gaji'] - rata_rata
    selisih_kuadrat = selisih ** 2

    total_selisih_kuadrat += selisih_kuadrat

variant = total_selisih_kuadrat / len(gaji)
deviasi = variant ** 0.5

print(f"Rata-rata: Rp {rata_rata:,.2f}")
print(f"Varians: {variant:,.2f}")
print(f"Deviasi: Rp.{deviasi:,.2f}")