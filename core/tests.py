from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Menu, PesanKontak


class GriyoSateTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='admin_test',
            password='password123',
        )
        self.menu_kambing = Menu.objects.create(
            nama='Sate Kambing Muda',
            kategori='kambing',
            deskripsi='Sate kambing empuk bumbu kecap.',
            harga=35000,
            level_pedas='sedang',
            tersedia=True,
        )
        self.menu_ayam = Menu.objects.create(
            nama='Sate Ayam Kacang',
            kategori='ayam',
            deskripsi='Sate ayam bakar arang bumbu kacang.',
            harga=20000,
            level_pedas='tidak',
            tersedia=True,
        )

    def test_halaman_beranda_tampil(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Griyo Sate IKKG')

    def test_kirim_pesan_kontak(self):
        response = self.client.post(reverse('index'), {
            'nama': 'Budi',
            'email': 'budi@example.com',
            'pesan': 'Apakah bisa pesan untuk acara?',
        })
        self.assertRedirects(response, reverse('index'))
        self.assertEqual(PesanKontak.objects.count(), 1)

    def test_filter_katalog_menu(self):
        response = self.client.get(reverse('menu_list'), {'kategori': 'kambing'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Sate Kambing Muda')
        self.assertNotContains(response, 'Sate Ayam Kacang')

    def test_tambah_menu_wajib_login(self):
        response = self.client.get(reverse('menu_create'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_crud_menu_setelah_login(self):
        self.client.force_login(self.user)

        # Tambah menu
        response_add = self.client.post(reverse('menu_create'), {
            'nama': 'Tongseng Kambing',
            'kategori': 'kambing',
            'deskripsi': 'Kuah santan gurih hangat.',
            'harga': 32000,
            'level_pedas': 'pedas',
            'tersedia': True,
        })
        self.assertRedirects(response_add, reverse('menu_list'))
        menu_baru = Menu.objects.get(nama='Tongseng Kambing')

        # Edit menu
        response_edit = self.client.post(
            reverse('menu_update', args=[menu_baru.pk]),
            {
                'nama': 'Tongseng Kambing Spesial',
                'kategori': 'kambing',
                'deskripsi': 'Kuah santan gurih ekstra rempah.',
                'harga': 38000,
                'level_pedas': 'pedas',
                'tersedia': True,
            },
        )
        self.assertRedirects(response_edit, reverse('menu_list'))
        menu_baru.refresh_from_db()
        self.assertEqual(menu_baru.nama, 'Tongseng Kambing Spesial')

        # Hapus menu
        response_del = self.client.post(reverse('menu_delete', args=[menu_baru.pk]))
        self.assertRedirects(response_del, reverse('menu_list'))
        self.assertFalse(Menu.objects.filter(pk=menu_baru.pk).exists())