vendors = [
    {
        "nama": "Rajawali Production",
        "harga": 10_000_000,
        "kualitas": 4
    },
    {
        "nama": "Ismaya Live",
        "harga": 15_000_000,
        "kualitas": 5
    },
    {
        "nama": "PK Entertaiment",
        "harga": 20_000_000,
        "kualitas": 4
    },
    {
        "nama": "Java Festival Prod",
        "harga": 5_000_000,
        "kualitas": 3
    },
    {
        "nama": "Boss creator",
        "harga": 100_000_000,
        "kualitas": 5
    },
]
# Normalisasi cost semakin murah semakin tinggi nilai normalisasi nya 
harga_max = max(vendor['harga'] for vendor in vendors)
harga_min = min(vendor['harga'] for vendor in vendors)

for vendor in vendors:
    """
    Rumus normalisasi cost 
    Xmax - X / Xmax - Xmin
    """
    hasil = (harga_max - vendor['harga']) / (harga_max - harga_min)

    vendor['harga_normalisasi'] = hasil

print(f"Normalisasi harga:\n")

for vendor in vendors: 
  print(f"{vendor['nama']}: {vendor['harga_normalisasi']:.2f}")

# Normalisasi benefir semakin tinggi kualitas semakin tinggi nilai normalisasi nya
kualitas_max = max(vendor['kualitas'] for vendor in vendors)
kualitas_min = min(vendor['kualitas'] for vendor in vendors)

for vendor in vendors:
   """
    Rumus normalisasi benefit 
    X - Xmin / Xmax - Xmin
    """
   hasil = (vendor['kualitas'] - kualitas_min) / (kualitas_max - kualitas_min)

   vendor['kualitas_normalisasi'] = hasil

print(f"\nNormalisasi kualitas:\n")

for vendor in vendors: 
  print(f"{vendor['nama']}: {vendor['kualitas_normalisasi']:.2f}")

# Perhitungan score
bobot_harga = 0.40
bobot_kualitas = 0.60

for vendor in vendors:
   skore = (vendor['harga_normalisasi'] * bobot_harga + vendor['kualitas_normalisasi'] * bobot_kualitas) 
   vendor['skore'] = skore

vendors.sort(key=lambda vendor: vendor['skore'], reverse=True)

for rank, vendor in enumerate(vendors, start=1):
   print(f"{rank} {vendor['nama']} - {vendor['skore']:.2f}")