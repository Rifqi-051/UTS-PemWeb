from django.db import models


class ProfilUMKM(models.Model):
    nama_usaha = models.CharField(max_length=100, default='Griyo Sate IKKG')
    tagline = models.CharField(
        max_length=200,
        default='Olahan Daging Kambing & Ayam Khas Sukoharjo'
    )
    deskripsi = models.TextField()
    alamat = models.CharField(
        max_length=255,
        default='Jl. Slamet Riyadi No. 128, Sukoharjo'
    )
    telepon = models.CharField(max_length=30, default='0812-3456-7890')
    email = models.EmailField(default='info@griyosateikkg.com')
    jam_buka = models.CharField(max_length=100, default='Setiap Hari, 10.00 - 22.00 WIB')

    class Meta:
        verbose_name_plural = 'Profil UMKM'

    def __str__(self):
        return self.nama_usaha


class Menu(models.Model):
    KATEGORI_CHOICES = [
        ('kambing', 'Olahan Kambing'),
        ('ayam', 'Olahan Ayam'),
        ('minuman', 'Minuman'),
    ]
    PEDAS_CHOICES = [
        ('tidak', 'Tidak Pedas'),
        ('sedang', 'Sedang'),
        ('pedas', 'Pedas'),
    ]

    nama = models.CharField(max_length=120)
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES)
    deskripsi = models.TextField()
    harga = models.PositiveIntegerField(help_text='Harga dalam Rupiah (tanpa titik)')
    level_pedas = models.CharField(max_length=20, choices=PEDAS_CHOICES, default='sedang')
    gambar = models.ImageField(upload_to='menu/', blank=True, null=True)
    tersedia = models.BooleanField(default=True)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.nama} ({self.get_kategori_display()})'


class Galeri(models.Model):
    judul = models.CharField(max_length=120)
    keterangan = models.CharField(max_length=255, blank=True)
    gambar = models.ImageField(upload_to='galeri/')
    diunggah_pada = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Galeri'

    def __str__(self):
        return self.judul


class PesanKontak(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField()
    pesan = models.TextField()
    dikirim_pada = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Pesan Kontak'

    def __str__(self):
        return f'{self.nama} - {self.dikirim_pada:%d/%m/%Y %H:%M}'