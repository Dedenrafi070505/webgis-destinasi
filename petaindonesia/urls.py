from django.urls import path
from . import views, view_peta

urlpatterns = [
    path(
        'welcome/',
        views.welcome,
        name='welcome'
    ),

    path(
        'petasatu/',
        view_peta.petasatu,
        name='petasatu'
    ),

    path(
        'petadua/',
        view_peta.petadua,
        name='petadua'
    ),

    path(
        'petakampus/',
        view_peta.petakampus,
        name='petakampus'
    ),

    # =========================
    # PETA PROVINSI
    # =========================
    path(
        'provinsi/',
        view_peta.peta_provinsi,
        name='peta_provinsi'
    ),

    path(
        'data-provinsi/',
        view_peta.data_provinsi,
        name='data_provinsi'
    ),

    # =========================
    # PETA PERTANIAN
    # =========================
    path(
        'pertanian/',
        view_peta.peta_pertanian,
        name='peta_pertanian'
    ),

    # =========================
    # DATA UMKM
    # =========================
    path(
        'data-umkm/',
        view_peta.data_umkm,
        name='data_umkm'
    ),

    # =========================
    # DATA DESTINASI WISATA
    # =========================
    path(
        'data-destinasi/',
        view_peta.data_destinasi,
        name='data_destinasi'
    ),

    # =========================
    # DASHBOARD UMKM LAMA
    # =========================
    path(
        'dashboard/',
        view_peta.dashboard_umkm,
        name='dashboard_umkm'
    ),

    # =========================
    # MENU UMKM
    # =========================
    path(
        'umkm/',
        view_peta.dashboard_umkm,
        name='umkm'
    ),

    # =========================
    # DASHBOARD UTAMA
    # =========================
    path(
        'home/',
        view_peta.dashboard_home,
        name='dashboard_home'
    ),

    # =========================
    # DESTINASI WISATA
    # =========================
    path(
        'destinasi/',
        view_peta.dashboard_destinasi,
        name='dashboard_destinasi'
    ),
]
