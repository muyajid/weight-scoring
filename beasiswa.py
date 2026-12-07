total_budget = 100_000_000

bobotKriteria = {
    "akademik": 0.30,
    "ekonomi": 0.50,
    "prestasi": 0.20
}

"""
Skala kriteria 
1 Sangat rendah 
2 Rendah 
3 Sedang
4 Tinggi
5 Sangat tinggi 
"""

siswaDaerah = [
    {
        "nama": "Herbertus",
        "akademik": 4,
        "ekonomi": 3,
        "prestasi": 4
    },
    {
        "nama": "Sigit",
        "akademik": 4,
        "ekonomi": 5,
        "prestasi": 2
    },
    {
        "nama": "Luhut",
        "akademik": 5,
        "ekonomi": 2,
        "prestasi": 5
    }
]

# skore = (skalaKriteria * bobotKriteria) + (skalaKriteria * bobotKriteria) ....
for siswa in siswaDaerah:
    skore = 0

    for kriteria, bobot in bobotKriteria.items():
        skore += siswa[kriteria] * bobot

    siswa["skore"] = skore

total_skore = sum(siswa['skore'] for siswa in siswaDaerah)

"""
Persentase = skore / total skore 
Alokasi = persentase * total_budget
"""

for siswa in siswaDaerah:
    persentase = siswa['skore'] / total_skore

    allokasi = persentase * total_budget

    siswa["persentase"] = persentase * 100
    siswa["allokasi"] = allokasi

print("Hasil:")

for siswa in siswaDaerah:
    print(f"\nNama Siswa    :   {siswa['nama']}")
    print(f"Skore   :   {siswa['skore']:.2f}")
    print(f"Persentase  :   {siswa['persentase']:.2f}%")
    print(f"Allokasi    :   {siswa['allokasi']:,.0f}")