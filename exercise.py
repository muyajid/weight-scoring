data_sekolah = [
    {"nama": "SMK A", "tingkat_kebutuhan": 9, "jumlah_siswa": 500, "kondisi_fasilitas": 4},
    {"nama": "SMK B", "tingkat_kebutuhan": 7, "jumlah_siswa": 800, "kondisi_fasilitas": 8},
    {"nama": "SMK C", "tingkat_kebutuhan": 8, "jumlah_siswa": 300, "kondisi_fasilitas": 6},
]

bobot_kriteria = {
    "tingkat_kebutuhan": 0.50,
    "jumlah_siswa": 0.30,
    "kondisi_fasilitas": 0.20
}

# Normalisasi memberi skala ke rentang data

tingkat_kebutuhan_max = max(sekolah['tingkat_kebutuhan'] for sekolah in data_sekolah)
tingkat_kebutuhan_min = min(sekolah['tingkat_kebutuhan'] for sekolah in data_sekolah)

jumlah_siswa_max = max(sekolah['jumlah_siswa'] for sekolah in data_sekolah)
jumlah_siswa_min = min(sekolah['jumlah_siswa'] for sekolah in data_sekolah)

kondisi_fasilitas_max = max(sekolah['kondisi_fasilitas'] for sekolah in data_sekolah)
kondisi_fasilitas_min = min(sekolah['kondisi_fasilitas'] for sekolah in data_sekolah)

# Normalisasi tingkat_kebutuhan & jumlah_siswa (benefit)
for sekolah in data_sekolah:
    hasil = (sekolah['tingkat_kebutuhan'] - tingkat_kebutuhan_min) / (tingkat_kebutuhan_max - tingkat_kebutuhan_min)
    sekolah["tingkat_kebutuhan_normalisasi"] = hasil

for sekolah in data_sekolah:
    hasil = (sekolah['jumlah_siswa'] - jumlah_siswa_min) / (jumlah_siswa_max - jumlah_siswa_min)
    sekolah["jumlah_siswa_normalisasi"] = hasil

# Normalisasi kondisi_fasilitas (cost)
for sekolah in data_sekolah:
    hasil = (kondisi_fasilitas_max - sekolah['kondisi_fasilitas']) / (kondisi_fasilitas_max - kondisi_fasilitas_min)
    sekolah["kondisi_fasilitas_normalisasi"] = hasil

for s in data_sekolah:
    print(
        f"Nama: {s['nama']}\n"
        f"Tingkat kebutuhan: {s['tingkat_kebutuhan_normalisasi']:.2f}\n"
        f"Jumlah siswa: {s['jumlah_siswa_normalisasi']:.2f}\n"
        f"Kondisi fasilitas: {s['kondisi_fasilitas_normalisasi']:.2f}\n"
    )

# Kasih score 
for sekolah in data_sekolah:
    skore = 0

    for kriteria, bobot in bobot_kriteria.items():
        skore += sekolah[f"{kriteria}_normalisasi"] * bobot

    sekolah['skore'] = skore

data_sekolah.sort(key=lambda sekolah: sekolah['skore'], reverse=True)

for rank, sekolah in enumerate(data_sekolah, start=1):
    print(f"{rank}. {sekolah['nama']} - {sekolah['skore']:.2f}")

total_budget = 1_000_000_000

total_skore = sum(sekolah['skore'] for sekolah in data_sekolah)

for sekolah in data_sekolah:
    persentase = sekolah['skore'] / total_skore
    allokasi = persentase * total_budget

    sekolah["allokasi"] = allokasi

print(f"\n")

for i, sekolah in enumerate(data_sekolah, start=1):
    print(f"{i}. {sekolah['nama']} - Rp.{sekolah['allokasi']:,.0f}")

total_alokasi = [sekolah['allokasi'] for sekolah in data_sekolah]

rata_rata = sum(total_alokasi) / len(total_alokasi)

total_selisih_kuadrat = 0

for sekolah in data_sekolah:
    selisih = sekolah['allokasi'] - rata_rata
    selisih_kuadrat = selisih **2

    total_selisih_kuadrat += selisih_kuadrat

variant = total_selisih_kuadrat / len(total_alokasi)
standar_deviasi = variant ** 0.5

print(f"Rata rata allokasi: {rata_rata}")
print(f"Variant: {variant}")
print(f"Standar deviasi: Rp.{standar_deviasi:,.0f}")