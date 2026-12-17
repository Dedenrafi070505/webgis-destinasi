import os
import json
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'webumkm.settings'
)

django.setup()

from django.db import transaction

from petaindonesia.models import (
    Province,
    Kabkota,
    Districts,
    KategoriUMKM,
    UMKM,
    DestinasiWisata
)


# ==========================================
# BACA DATA JSON
# ==========================================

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
# IMPORT DATABASE
# ==========================================

with transaction.atomic():

    # --------------------------------------
    # 1. PROVINCE
    # --------------------------------------

    print('Mengimpor Province...')

    existing_province = set(
        Province.objects.values_list('id', flat=True)
    )

    province_data = []

    for item in data['provinces']:

        if item['id'] in existing_province:
            Province.objects.filter(
                id=item['id']
            ).update(
                name=item['name'],
                alt_name=item['alt_name'],
                latitude=item['latitude'],
                longitude=item['longitude']
            )

        else:
            province_data.append(
                Province(
                    id=item['id'],
                    name=item['name'],
                    alt_name=item['alt_name'],
                    latitude=item['latitude'],
                    longitude=item['longitude']
                )
            )

    if province_data:
        Province.objects.bulk_create(
            province_data,
            batch_size=500
        )

    print(
        f'Province selesai: {Province.objects.count()}'
    )


    # --------------------------------------
    # 2. KABUPATEN / KOTA
    # --------------------------------------

    print('Mengimpor Kabupaten/Kota...')

    existing_kabkota = set(
        Kabkota.objects.values_list('id', flat=True)
    )

    kabkota_data = []

    for item in data['kabkota']:

        if item['id'] in existing_kabkota:
            Kabkota.objects.filter(
                id=item['id']
            ).update(
                province_id=item['province_id'],
                name=item['name'],
                alt_name=item['alt_name'],
                latitude=item['latitude'],
                longitude=item['longitude']
            )

        else:
            kabkota_data.append(
                Kabkota(
                    id=item['id'],
                    province_id=item['province_id'],
                    name=item['name'],
                    alt_name=item['alt_name'],
                    latitude=item['latitude'],
                    longitude=item['longitude']
                )
            )

    if kabkota_data:
        Kabkota.objects.bulk_create(
            kabkota_data,
            batch_size=500
        )

    print(
        f'Kabupaten/Kota selesai: {Kabkota.objects.count()}'
    )


    # --------------------------------------
    # 3. KECAMATAN
    # --------------------------------------

    print('Mengimpor Kecamatan...')

    existing_districts = set(
        Districts.objects.values_list('id', flat=True)
    )

    district_data = []

    for item in data['districts']:

        if item['id'] in existing_districts:
            continue

        district_data.append(
            Districts(
                id=item['id'],
                regency_id=item['regency_id'],
                name=item['name'],
                alt_name=item['alt_name'],
                latitude=item['latitude'],
                longitude=item['longitude']
            )
        )

    if district_data:

        Districts.objects.bulk_create(
            district_data,
            batch_size=1000
        )

    print(
        f'Kecamatan selesai: {Districts.objects.count()}'
    )


    # --------------------------------------
    # 4. KATEGORI UMKM
    # --------------------------------------

    print('Mengimpor Kategori UMKM...')

    existing_kategori = set(
        KategoriUMKM.objects.values_list('id', flat=True)
    )

    kategori_data = []

    for item in data['kategori_umkm']:

        if item['id'] in existing_kategori:
            KategoriUMKM.objects.filter(
                id=item['id']
            ).update(
                nama=item['nama']
            )

        else:
            kategori_data.append(
                KategoriUMKM(
                    id=item['id'],
                    nama=item['nama']
                )
            )

    if kategori_data:
        KategoriUMKM.objects.bulk_create(
            kategori_data,
            batch_size=100
        )

    print(
        f'Kategori UMKM selesai: {KategoriUMKM.objects.count()}'
    )


    # --------------------------------------
    # 5. UMKM
    # --------------------------------------

    print('Mengimpor UMKM...')

    existing_umkm = set(
        UMKM.objects.values_list('id', flat=True)
    )

    umkm_data = []

    for item in data['umkm']:

        if item['id'] in existing_umkm:
            continue

        umkm_data.append(
            UMKM(
                id=item['id'],
                nama=item['nama'],
                afiliasi_franchise=item['afiliasi_franchise'],
                latitude=item['latitude'],
                longitude=item['longitude'],
                rating=item['rating'],
                jml_review=item['jml_review'],
                kecamatan_id=item['kecamatan_id'],
                kategori_umkm_id=item['kategori_umkm_id'],
                kategori_harga=item['kategori_harga'],
                lokasi_jalan=item['lokasi_jalan'],
                bisa_order_online=item['bisa_order_online'],
                klaster=item['klaster'],
                label_klaster=item['label_klaster']
            )
        )

    if umkm_data:

        UMKM.objects.bulk_create(
            umkm_data,
            batch_size=500
        )

    print(
        f'UMKM selesai: {UMKM.objects.count()}'
    )


    # --------------------------------------
    # 6. DESTINASI WISATA
    # --------------------------------------

    print('Mengimpor Destinasi Wisata...')

    existing_destinasi = set(
        DestinasiWisata.objects.values_list(
            'id',
            flat=True
        )
    )

    destinasi_data = []

    for item in data['destinasi']:

        if item['id'] in existing_destinasi:
            continue

        destinasi_data.append(
            DestinasiWisata(
                id=item['id'],
                nama=item['nama'],
                provinsi=item['provinsi'],
                kabupaten_kota=item['kabupaten_kota'],
                kategori=item['kategori'],
                latitude=item['latitude'],
                longitude=item['longitude']
            )
        )

    if destinasi_data:

        DestinasiWisata.objects.bulk_create(
            destinasi_data,
            batch_size=100
        )

    print(
        f'Destinasi selesai: {DestinasiWisata.objects.count()}'
    )


# ==========================================
# HASIL AKHIR
# ==========================================

print()
print('==========================================')
print(' IMPORT BERHASIL')
print('==========================================')
print(
    f'Province       : {Province.objects.count()}'
)
print(
    f'Kabupaten/Kota : {Kabkota.objects.count()}'
)
print(
    f'Kecamatan      : {Districts.objects.count()}'
)
print(
    f'Kategori UMKM  : {KategoriUMKM.objects.count()}'
)
print(
    f'UMKM           : {UMKM.objects.count()}'
)
print(
    f'Destinasi       : {DestinasiWisata.objects.count()}'
)
print('==========================================')