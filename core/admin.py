from django.contrib import admin
from .models import ProfilUMKM, Menu, Galeri, PesanKontak


@admin.register(ProfilUMKM)
class ProfilUMKMAdmin(admin.ModelAdmin):
    list_display = ('nama_usaha', 'telepon', 'email', 'jam_buka')


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('nama', 'kategori', 'harga', 'level_pedas', 'tersedia')
    list_filter = ('kategori', 'level_pedas', 'tersedia')
    search_fields = ('nama', 'deskripsi')


@admin.register(Galeri)
class GaleriAdmin(admin.ModelAdmin):
    list_display = ('judul', 'diunggah_pada')


@admin.register(PesanKontak)
class PesanKontakAdmin(admin.ModelAdmin):
    list_display = ('nama', 'email', 'dikirim_pada')
    search_fields = ('nama', 'email', 'pesan')