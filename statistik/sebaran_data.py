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

anggaran.sort()
nilai_tengah = len(anggaran) // 2
print(f"Median: Rp.{anggaran[nilai_tengah]:,.0f}")

mean = sum(anggaran) / len(anggaran)
print(f"Mean: Rp.{mean:,.0f}")

terbesar = max(anggaran)
terkecil = min(anggaran)
print(f"Terbesar: Rp.{terbesar:,.0f}")
print(f"Terkecil: Rp.{terkecil:,.0f}")

rentang = terbesar - terkecil
print(f"Rentang anggaran: Rp.{rentang:,.0f}")