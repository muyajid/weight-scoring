opds = [
    {
        "nama": "Dinas Pendidikan",
        "anggaran": 80_000_000_000
    },
    {
        "nama": "Dinas Kesehatan",
        "anggaran": 70_000_000_000
    },
    {
        "nama": "Dinas PUPR",
        "anggaran": 100_000_000_000
    },
    {
        "nama": "Dinas Sosial",
        "anggaran": 40_000_000_000
    },
    {
        "nama": "Dinas Perhubungan",
        "anggaran": 30_000_000_000
    }
]

anggaran = [opd['anggaran'] for opd in opds]
print(f"Anggaran: {anggaran}")

total = sum(anggaran)
print(f"Total anggaran: {total}")

rata_rata = total / len(anggaran)
print(f"Rata rata anggaran: {rata_rata}")

terbesar = max(anggaran)
terkecil = min(anggaran)

print(f"Nilai terbesar: {terbesar}")
print(f"Nilai terkecil: {terkecil}")

anggaran.sort()

index_tengah = len(anggaran) // 2
median = anggaran[index_tengah]

print(f"Median:  {median}")