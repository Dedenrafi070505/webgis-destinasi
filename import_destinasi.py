import os
import django
import csv

# Setup Django
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'webumkm.settings'
)

django.setup()

from petaindonesia.models import DestinasiWisata


# ==========================================
# FILE CSV
# ==========================================

FILE_CSV = 'data_destinasi_jawa.csv'


# ==========================================
# IMPORT DATA
# ==========================================

jumlah_masuk = 0
jumlah_dilewati = 0


with open(
    FILE_CSV,
    mode='r',
    encoding='utf-8-sig'
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        try:

            destinasi_id = int(row['id'])

            nama = row['nama'].strip()

            provinsi = row['provinsi'].strip()

            kabupaten_kota = row[
                'kabupaten_kota'
            ].strip()

            kategori = row[
                'kategori'
            ].strip()

            latitude = float(
                row['latitude']
            )

            longitude = float(
                row['longitude']
            )


            # Cek apakah ID sudah ada
            if DestinasiWisata.objects.filter(
                id=destinasi_id
            ).exists():

                print(
                    f"Data nomor {destinasi_id} "
                    f"dilewati karena sudah ada."
                )

                jumlah_dilewati += 1

                continue


            # Simpan data
            DestinasiWisata.objects.create(

                id=destinasi_id,

                nama=nama,

                provinsi=provinsi,

                kabupaten_kota=kabupaten_kota,

                kategori=kategori,

                latitude=latitude,

                longitude=longitude

            )


            print(
                f"Berhasil: {nama}"
            )

            jumlah_masuk += 1


        except Exception as e:

            print(
                f"Data {row.get('id')} gagal: {e}"
            )

            jumlah_dilewati += 1


# ==========================================
# HASIL
# ==========================================

print()
print(
    '=========================================='
)

print(
    f'Data berhasil dimasukkan : {jumlah_masuk}'
)

print(
    f'Data dilewati            : {jumlah_dilewati}'
)

print(
    f'Total data di database   : '
    f'{DestinasiWisata.objects.count()}'
)

print(
    '=========================================='
)