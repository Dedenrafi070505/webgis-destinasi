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

    # Hilangkan koma di akhir koordinat
    teks = teks.replace(',', '')

    # Perbaiki double minus
    teks = teks.replace('--', '-')

    hasil = re.search(
        r'-?\d+(?:\.\d+)?',
        teks
    )

    if hasil is None:
        return 0

    return float(hasil.group())


# ==========================================
# FUNGSI MEMBACA JUMLAH REVIEW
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
# BACA FILE CSV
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

        # ==================================
        # NAMA UMKM
        # ==================================

        nama = row[
            '2. Nama UMKM Coffee shop'
        ].strip()

        if nama == '':

            print(
                f'Data nomor {no} dilewati karena nama UMKM kosong.'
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
        # LATITUDE
        # ==================================

        latitude = ambil_angka(
            row[
                '3. Koordinat GPS: Latitude'
            ]
        )


        # ==================================
        # LONGITUDE
        # ==================================

        longitude = ambil_angka(
            row[
                '4. Koordinat GPS: Longitude'
            ]
        )


        # ==================================
        # KECAMATAN
        # ==================================

        kecamatan_text = row[
            'Kecamatan Lokasi UMKM'
        ].strip()

        if kecamatan_text == '':

            print(
                f'Data nomor {no} dilewati karena kecamatan kosong.'
            )

            continue


        # Ambil nama kecamatan setelah tanda "-"
        #
        # Contoh:
        # 327604 - Limo
        #
        # yang diambil:
        # Limo

        try:

            nama_kecamatan = (
                kecamatan_text
                .split(' - ', 1)[1]
                .strip()
            )

        except IndexError:

            print(
                f'Data nomor {no} dilewati karena format kecamatan tidak valid: {kecamatan_text}'
            )

            continue


        # ==================================
        # CARI KECAMATAN DI DATABASE
        # BERDASARKAN NAMA
        # ==================================

        kecamatan = Districts.objects.filter(
            name__iexact=nama_kecamatan
        ).first()


        if kecamatan is None:

            print(
                f'Data nomor {no} dilewati karena kecamatan {nama_kecamatan} tidak ditemukan.'
            )

            continue


        # Ambil ID kecamatan yang benar
        kecamatan_id = kecamatan.id


        # ==================================
        # JUMLAH REVIEW
        # ==================================

        jml_review = ambil_review(
            row[
                '6. Jumlah Review (Komentar)'
            ]
        )


        # ==================================
        # KATEGORI HARGA
        # ==================================

        kategori_harga = row[
            'Range Kategori Harga'
        ].strip()


        # ==================================
        # LOKASI JALAN
        # ==================================

        lokasi_jalan = row[
            '7. Lokasi UMKM berada di tepi jalan jenis apa?'
        ].strip()


        # ==================================
        # AFILIASI FRANCHISE
        # ==================================

        afiliasi = row[
            'Afiliasi Franchise coffee shop'
        ].strip()


        # ==================================
        # BISA ORDER ONLINE
        # ==================================

        order_online = row[
            'Bisa Order Online'
        ].strip()


        # ==================================
        # BUAT DATA UMKM
        # ==================================

        umkm = UMKM(

            id=no,

            nama=nama,

            afiliasi_franchise=afiliasi,

            latitude=latitude,

            longitude=longitude,

            rating=rating,

            jml_review=jml_review,

            kecamatan_id=kecamatan_id,

            kategori_umkm_id=1,

            kategori_harga=kategori_harga,

            lokasi_jalan=lokasi_jalan,

            bisa_order_online=order_online,

            klaster=0,

            label_klaster=''
        )


        data_umkm.append(umkm)


# ==========================================
# MASUKKAN DATA KE DATABASE
# ==========================================

if len(data_umkm) > 0:

    UMKM.objects.bulk_create(
        data_umkm,
        batch_size=100
    )


# ==========================================
# HASIL
# ==========================================

print(
    f'Berhasil memasukkan {len(data_umkm)} data UMKM.'
)