
from django.contrib import admin
from .models import Province, Kabkota, Districts


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')
    search_fields = ('name',)
    list_filter = ('province',)


@admin.register(Districts)
class DistrictsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'regency', 'alt_name')
    search_fields = ('id', 'name', 'alt_name')
    list_filter = ('regency',)
    ordering = ('id',)
