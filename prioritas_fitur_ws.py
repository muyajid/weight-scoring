bobotKriteria = {
    "Dampak pengguna": 0.40,
    "Potensi pendapatan": 0.30,
    "Tingkat urgensi": 0.20,
    "Kemudahan pengembangan": 0.10
}

penilaianFitur = [
    {
        "nama": "Checkout",
        "Dampak pengguna": 5,
        "Potensi pendapatan": 5,
        "Tingkat urgensi": 5,
        "Kemudahan pengembangan": 3
    },
    {
        "nama": "Pencarian",
        "Dampak pengguna": 4,
        "Potensi pendapatan": 4,
        "Tingkat urgensi": 4,
        "Kemudahan pengembangan": 4
    },
    {
        "nama": "Notifikasi",
        "Dampak pengguna": 3,
        "Potensi pendapatan": 3,
        "Tingkat urgensi": 2,
        "Kemudahan pengembangan": 5
    },
    {
        "nama": "Wishlist",
        "Dampak pengguna": 3,
        "Potensi pendapatan": 2,
        "Tingkat urgensi": 2,
        "Kemudahan pengembangan": 5
    },
]

for fitur in penilaianFitur:
    skore = 0

    for kriteria, bobot in bobotKriteria.items():
        skore += fitur[kriteria] * bobot

    fitur["skore"] = skore

penilaianFitur.sort(key=lambda fitur: fitur['skore'], reverse=True)

for urutan, fitur in enumerate(penilaianFitur, start=1): 
      print(
        urutan,
        fitur["nama"],
        f"{fitur['skore']:.2f}"
    )
