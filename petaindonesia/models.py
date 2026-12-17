from django.db import models


class Province(models.Model):
    id = models.BigIntegerField(primary_key=True)
    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'provinces'
        verbose_name = 'Provinsi'
        verbose_name_plural = 'Daftar Provinsi'

    def __str__(self):
        return self.name


class Kabkota(models.Model):
    id = models.BigIntegerField(primary_key=True)

    province = models.ForeignKey(
        'Province',
        on_delete=models.CASCADE,
        db_column='province_id',
        related_name='kabkota',
        db_constraint=True
    )

    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'regencies'
        verbose_name = 'Kabupaten/Kota'
        verbose_name_plural = 'Daftar Kabupaten/Kota'

    def __str__(self):
        return self.name


# MODEL KECAMATAN (DISTRICTS)
class Districts(models.Model):
    id = models.BigIntegerField(primary_key=True)

    regency = models.ForeignKey(
        'Kabkota',
        on_delete=models.CASCADE,
        db_column='regency_id',
        related_name='districts'
    )

    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'districts'
        verbose_name = 'Kecamatan'
        verbose_name_plural = 'Daftar Kecamatan'

    def __str__(self):
        return self.name


# MODEL KATEGORI UMKM
class KategoriUMKM(models.Model):
    id = models.BigAutoField(primary_key=True)
    nama = models.CharField(max_length=45)

    class Meta:
        db_table = 'kategori_umkm'
        verbose_name = 'Kategori UMKM'
        verbose_name_plural = 'Daftar Kategori UMKM'

    def __str__(self):
        return self.nama


# MODEL UMKM
class UMKM(models.Model):
    id = models.BigAutoField(primary_key=True)

    nama = models.CharField(max_length=100)

    afiliasi_franchise = models.CharField(
        max_length=100,
        default=''
    )

    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    rating = models.FloatField(default=0)
    jml_review = models.IntegerField(default=0)

    kecamatan = models.ForeignKey(
        'Districts',
        on_delete=models.CASCADE,
        db_column='kecamatan_id',
        related_name='umkm'
    )

    kategori_umkm = models.ForeignKey(
        'KategoriUMKM',
        on_delete=models.CASCADE,
        db_column='kategori_umkm_id',
        related_name='umkm'
    )

    kategori_harga = models.CharField(
        max_length=100,
        default=''
    )

    lokasi_jalan = models.CharField(
        max_length=255,
        default=''
    )

    bisa_order_online = models.CharField(
        max_length=10,
        default=''
    )

    klaster = models.IntegerField(default=0)

    label_klaster = models.CharField(
        max_length=100,
        default=''
    )

    class Meta:
        db_table = 'umkm'
        verbose_name = 'UMKM'
        verbose_name_plural = 'Daftar UMKM'

    def __str__(self):
        return self.nama
    # ==========================================
# MODEL DESTINASI WISATA
# ==========================================

class DestinasiWisata(models.Model):

    id = models.BigAutoField(primary_key=True)

    nama = models.CharField(
        max_length=255
    )

    provinsi = models.CharField(
        max_length=100
    )

    kabupaten_kota = models.CharField(
        max_length=100,
        default=''
    )

    kategori = models.CharField(
        max_length=100,
        default=''
    )

    latitude = models.FloatField(
        default=0
    )

    longitude = models.FloatField(
        default=0
    )

    class Meta:
        db_table = 'destinasi_wisata'
        verbose_name = 'Destinasi Wisata'
        verbose_name_plural = 'Daftar Destinasi Wisata'

    def __str__(self):
        return self.nama