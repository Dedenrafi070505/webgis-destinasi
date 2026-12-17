from django.urls import path
from . import views, view_peta


urlpatterns = [

    # ==========================================
    # HEALTH CHECK
    # ==========================================
path(
    '',
    view_peta.dashboard_umkm,
    name='home'
),
    path(
        'healthz/',
        view_peta.healthz,
        name='healthz'
    ),


    # ==========================================
    # HALAMAN PETA LAMA
    # ==========================================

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


    # ==========================================
    # PETA PROVINSI
    # ==========================================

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


    # ==========================================
    # PETA PERTANIAN
    # ==========================================

    path(
        'pertanian/',
        view_peta.peta_pertanian,
        name='peta_pertanian'
    ),


    # ==========================================
    # DATA UMKM
    # ==========================================

    path(
        'data-umkm/',
        view_peta.data_umkm,
        name='data_umkm'
    ),


    # ==========================================
    # DATA DESTINASI
    # ==========================================

    path(
        'data-destinasi/',
        view_peta.data_destinasi,
        name='data_destinasi'
    ),


    # ==========================================
    # DASHBOARD UTAMA
    # ==========================================

    path(
        'dashboard/',
        view_peta.dashboard_umkm,
        name='dashboard_umkm'
    ),

    path(
        'umkm/',
        view_peta.dashboard_umkm,
        name='umkm'
    ),


    # ==========================================
    # DASHBOARD HOME
    # ==========================================

    path(
        'home/',
        view_peta.dashboard_home,
        name='dashboard_home'
    ),


    # ==========================================
    # DASHBOARD DESTINASI
    # ==========================================

    path(
        'destinasi/',
        view_peta.dashboard_destinasi,
        name='dashboard_destinasi'
    ),
]