import os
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

print('==========================================')
print(' CEK DATABASE PRODUCTION')
print('==========================================')

print(f'Province       : {Province.objects.count()}')
print(f'Kabupaten/Kota : {Kabkota.objects.count()}')
print(f'Kecamatan      : {Districts.objects.count()}')
print(f'Kategori UMKM  : {KategoriUMKM.objects.count()}')
print(f'UMKM           : {UMKM.objects.count()}')
print(f'Destinasi      : {DestinasiWisata.objects.count()}')

print('==========================================')