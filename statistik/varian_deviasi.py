opds = [
    {"nama": "Pendidikan", "anggaran": 50},
    {"nama": "Kesehatan", "anggaran": 55},
    {"nama": "PUPR", "anggaran": 60},
    {"nama": "Sosial", "anggaran": 65},
    {"nama": "Perhubungan", "anggaran": 70}
]

anggaran = [opd['anggaran'] for opd in opds]

rata_rata = sum(anggaran) / len(anggaran)
print(f"Rata-rata: {rata_rata}")

total_selisih = 0

for nilai in anggaran:
    selisih = nilai - rata_rata
    selisih_kuadrat = selisih **2

    total_selisih += selisih_kuadrat

varian = total_selisih / len(anggaran)
print(f"Varian: {varian}")

deviasi_standar = varian ** 0.5
print(f"Deviasi: {deviasi_standar:,.0f}")