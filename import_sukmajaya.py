import os
import csv
import django
import re

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'webumkm.settings'
)

django.setup()

from petaindonesia.models import UMKM, Districts


# ==========================================
# FUNGSI MEMBACA ANGKA
# ==========================================

def ambil_angka(teks):

    teks = str(teks).strip()

    if teks == '':
        return 0

    teks = teks.replace(',', '')
    teks = teks.replace('--', '-')

    hasil = re.search(
        r'-?\d+(?:\.\d+)?',
        teks
    )

    if hasil is None:
        return 0

    return float(hasil.group())


# ==========================================
# FUNGSI MEMBACA REVIEW
# ==========================================

def ambil_review(teks):

    teks = str(teks).strip()

    if teks == '':
        return 0

    angka = re.sub(
        r'[^0-9]',
        '',
        teks
    )

    if angka == '':
        return 0

    return int(angka)


# ==========================================
# CARI KECAMATAN SUKMAJAYA
# ==========================================

kecamatan = Districts.objects.filter(
    name__iexact='SUKMA JAYA'
).first()


if kecamatan is None:

    print('Kecamatan SUKMA JAYA tidak ditemukan.')

    exit()


print(
    f'Kecamatan ditemukan: {kecamatan.name} - ID {kecamatan.id}'
)


# ==========================================
# BACA CSV
# ==========================================

with open(
    'umkm.csv',
    'r',
    encoding='utf-8-sig',
    newline=''
) as file:

    reader = csv.DictReader(file)

    data_umkm = []

    for no, row in enumerate(reader, start=1):

        kecamatan_text = row[
            'Kecamatan Lokasi UMKM'
        ].strip()


        # Hanya proses Sukmajaya
        if 'Sukmajaya' not in kecamatan_text:

            continue


        # ==================================
        # NAMA
        # ==================================

        nama = row[
            '2. Nama UMKM Coffee shop'
        ].strip()


        if nama == '':

            print(
                f'Data nomor {no} dilewati karena nama kosong.'
            )

            continue


        # ==================================
        # CEK ID
        # ==================================

        if UMKM.objects.filter(id=no).exists():

            print(
                f'Data nomor {no} sudah ada, dilewati.'
            )

            continue


        # ==================================
        # RATING
        # ==================================

        rating_text = row[
            '5. Rating'
        ].strip()

        if rating_text == '':

            rating = 0

        else:

            rating_text = rating_text.replace(
                ',',
                '.'
            )

            hasil_rating = re.search(
                r'\d+(?:\.\d+)?',
                rating_text
            )

            if hasil_rating:

                rating = float(
                    hasil_rating.group()
                )

            else:

                rating = 0


        # ==================================
        # KOORDINAT
        # ==================================

        latitude = ambil_angka(
            row[
                '3. Koordinat GPS: Latitude'
            ]
        )

        longitude = ambil_angka(
            row[
                '4. Koordinat GPS: Longitude'
            ]
        )


        # ==================================
        # REVIEW
        # ==================================

        jml_review = ambil_review(
            row[
                '6. Jumlah Review (Komentar)'
            ]
        )


        # ==================================
        # DATA LAINNYA
        # ==================================

        kategori_harga = row[
            'Range Kategori Harga'
        ].strip()

        lokasi_jalan = row[
            '7. Lokasi UMKM berada di tepi jalan jenis apa?'
        ].strip()

        afiliasi = row[
            'Afiliasi Franchise coffee shop'
        ].strip()

        order_online = row[
            'Bisa Order Online'
        ].strip()


        # ==================================
        # BUAT DATA
        # ==================================

        umkm = UMKM(

            id=no,

            nama=nama,

            afiliasi_franchise=afiliasi,

            latitude=latitude,

            longitude=longitude,

            rating=rating,

            jml_review=jml_review,

            kecamatan_id=kecamatan.id,

            kategori_umkm_id=1,

            kategori_harga=kategori_harga,

            lokasi_jalan=lokasi_jalan,

            bisa_order_online=order_online,

            klaster=0,

            label_klaster=''
        )


        data_umkm.append(umkm)


# ==========================================
# MASUKKAN DATA
# ==========================================

if len(data_umkm) > 0:

    UMKM.objects.bulk_create(
        data_umkm,
        batch_size=100
    )


print(
    f'Berhasil memasukkan {len(data_umkm)} data Sukmajaya.'
)