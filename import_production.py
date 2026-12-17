import os
import json
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'webumkm.settings'
)

django.setup()

from petaindonesia.models import (
    Province,
    Kabkota,
    Districts,
    KategoriUMKM,
    UMKM,
    DestinasiWisata
)


with open(
    'data_production.json',
    'r',
    encoding='utf-8'
) as file:

    data = json.load(file)


print('==========================================')
print(' IMPORT DATA PRODUCTION')
print('==========================================')


# ==========================================
# 1. PROVINCE
# ==========================================

print('Mengimpor Province...')

for item in data['provinces']:

    Province.objects.update_or_create(
        id=item['id'],
        defaults={
            'name': item['name'],
            'alt_name': item['alt_name'],
            'latitude': item['latitude'],
            'longitude': item['longitude'],
        }
    )

print(
    f"Province selesai: {Province.objects.count()}"
)


# ==========================================
# 2. KABUPATEN / KOTA
# ==========================================

print('Mengimpor Kabupaten/Kota...')

for item in data['kabkota']:

    Kabkota.objects.update_or_create(
        id=item['id'],
        defaults={
            'province_id': item['province_id'],
            'name': item['name'],
            'alt_name': item['alt_name'],
            'latitude': item['latitude'],
            'longitude': item['longitude'],
        }
    )

print(
    f"Kabupaten/Kota selesai: {Kabkota.objects.count()}"
)


# ==========================================
# 3. KECAMATAN
# ==========================================

print('Mengimpor Kecamatan...')

for item in data['districts']:

    Districts.objects.update_or_create(
        id=item['id'],
        defaults={
            'regency_id': item['regency_id'],
            'name': item['name'],
            'alt_name': item['alt_name'],
            'latitude': item['latitude'],
            'longitude': item['longitude'],
        }
    )

print(
    f"Kecamatan selesai: {Districts.objects.count()}"
)


# ==========================================
# 4. KATEGORI UMKM
# ==========================================

print('Mengimpor Kategori UMKM...')

for item in data['kategori_umkm']:

    KategoriUMKM.objects.update_or_create(
        id=item['id'],
        defaults={
            'nama': item['nama'],
        }
    )

print(
    f"Kategori UMKM selesai: {KategoriUMKM.objects.count()}"
)


# ==========================================
# 5. UMKM
# ==========================================

print('Mengimpor UMKM...')

for item in data['umkm']:

    UMKM.objects.update_or_create(
        id=item['id'],
        defaults={
            'nama': item['nama'],
            'afiliasi_franchise': item['afiliasi_franchise'],
            'latitude': item['latitude'],
            'longitude': item['longitude'],
            'rating': item['rating'],
            'jml_review': item['jml_review'],
            'kecamatan_id': item['kecamatan_id'],
            'kategori_umkm_id': item['kategori_umkm_id'],
            'kategori_harga': item['kategori_harga'],
            'lokasi_jalan': item['lokasi_jalan'],
            'bisa_order_online': item['bisa_order_online'],
            'klaster': item['klaster'],
            'label_klaster': item['label_klaster'],
        }
    )

print(
    f"UMKM selesai: {UMKM.objects.count()}"
)


# ==========================================
# 6. DESTINASI WISATA
# ==========================================

print('Mengimpor Destinasi Wisata...')

for item in data['destinasi']:

    DestinasiWisata.objects.update_or_create(
        id=item['id'],
        defaults={
            'nama': item['nama'],
            'provinsi': item['provinsi'],
            'kabupaten_kota': item['kabupaten_kota'],
            'kategori': item['kategori'],
            'latitude': item['latitude'],
            'longitude': item['longitude'],
        }
    )

print(
    f"Destinasi selesai: {DestinasiWisata.objects.count()}"
)


print()
print('==========================================')
print(' IMPORT BERHASIL')
print('==========================================')
print(f"Province       : {Province.objects.count()}")
print(f"Kabupaten/Kota : {Kabkota.objects.count()}")
print(f"Kecamatan      : {Districts.objects.count()}")
print(f"Kategori UMKM  : {KategoriUMKM.objects.count()}")
print(f"UMKM           : {UMKM.objects.count()}")
print(f"Destinasi      : {DestinasiWisata.objects.count()}")
print('==========================================')