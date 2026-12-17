from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from .models import Province, UMKM, DestinasiWisata
from django.http import HttpResponse

def healthz(request):
    return HttpResponse("OK")
# ==========================================
# HALAMAN PETA LAMA
# ==========================================

def petasatu(request):
    return render(
        request,
        'petaindonesia/petasatu.html'
    )


def petadua(request):
    return render(
        request,
        'petaindonesia/petadua.html'
    )


def petakampus(request):
    return render(
        request,
        'petaindonesia/petakampus.html'
    )


# ==========================================
# PETA PROVINSI
# ==========================================

def peta_provinsi(request):
    return render(
        request,
        'petaindonesia/peta_provinsi.html'
    )


def data_provinsi(request):

    provinces = Province.objects.all().order_by('id')

    data = list(
        provinces.values(
            'id',
            'name',
            'latitude',
            'longitude'
        )
    )

    return JsonResponse(
        data,
        safe=False
    )


# ==========================================
# PETA PERTANIAN
# ==========================================

def peta_pertanian(request):
    return render(
        request,
        'petaindonesia/peta_pertanian.html'
    )


# ==========================================
# DATA UMKM
# ==========================================

def data_umkm(request):

    umkm = UMKM.objects.select_related(
        'kecamatan',
        'kategori_umkm'
    ).values(
        'id',
        'nama',
        'latitude',
        'longitude',
        'rating',
        'jml_review',
        'kategori_harga',
        'lokasi_jalan',
        'bisa_order_online',
        'kecamatan__name',
        'kategori_umkm__nama'
    )

    data = list(umkm)

    return JsonResponse(
        data,
        safe=False
    )


# ==========================================
# DASHBOARD UMKM
# ==========================================

@login_required
def dashboard_umkm(request):
    return render(
        request,
        'petaindonesia/dashboard_umkm.html'
    )


# ==========================================
# DASHBOARD UTAMA
# ==========================================

@login_required
def dashboard_home(request):
    return render(
        request,
        'petaindonesia/dashboard_home.html'
    )


# ==========================================
# DASHBOARD DESTINASI WISATA
# ==========================================

@login_required
def dashboard_destinasi(request):
    return render(
        request,
        'petaindonesia/dashboard_destinasi.html'
    )


# ==========================================
# DATA DESTINASI WISATA
# ==========================================

def data_destinasi(request):

    destinasi = DestinasiWisata.objects.all().order_by('id')

    data = list(
        destinasi.values(
            'id',
            'nama',
            'provinsi',
            'kabupaten_kota',
            'kategori',
            'latitude',
            'longitude'
        )
    )

    return JsonResponse(
        data,
        safe=False
    )
