from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MenuForm, PesanKontakForm
from .models import Galeri, Menu, ProfilUMKM


def index(request):
    if request.method == 'POST':
        form = PesanKontakForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pesan Anda berhasil dikirim. Terima kasih!')
            return redirect('index')
        messages.error(request, 'Mohon periksa kembali isian formulir kontak Anda.')
    else:
        form = PesanKontakForm()

    profil = ProfilUMKM.objects.first()
    menu_unggulan = Menu.objects.filter(tersedia=True).order_by('-dibuat_pada')[:6]
    galeri = Galeri.objects.all().order_by('-diunggah_pada')[:6]

    return render(request, 'index.html', {
        'profil': profil,
        'menu_unggulan': menu_unggulan,
        'galeri': galeri,
        'form': form,
    })


def menu_list(request):
    q = request.GET.get('q', '').strip()
    kategori = request.GET.get('kategori', '').strip()
    daftar_menu = Menu.objects.all().order_by('-dibuat_pada')

    if q:
        daftar_menu = daftar_menu.filter(Q(nama__icontains=q) | Q(deskripsi__icontains=q))
    if kategori:
        daftar_menu = daftar_menu.filter(kategori=kategori)

    return render(request, 'menu_list.html', {
        'daftar_menu': daftar_menu,
        'q': q,
        'kategori_aktif': kategori,
    })


@login_required
def menu_create(request):
    if request.method == 'POST':
        form = MenuForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Menu baru berhasil ditambahkan ke database.')
            return redirect('menu_list')
    else:
        form = MenuForm()
    return render(request, 'menu_form.html', {'form': form, 'is_edit': False})


@login_required
def menu_update(request, pk):
    menu = get_object_or_404(Menu, pk=pk)
    if request.method == 'POST':
        form = MenuForm(request.POST, request.FILES, instance=menu)
        if form.is_valid():
            form.save()
            messages.success(request, f'Menu "{menu.nama}" berhasil diperbarui.')
            return redirect('menu_list')
    else:
        form = MenuForm(instance=menu)
    return render(request, 'menu_form.html', {'form': form, 'is_edit': True, 'menu': menu})


@login_required
def menu_delete(request, pk):
    menu = get_object_or_404(Menu, pk=pk)
    if request.method == 'POST':
        nama = menu.nama
        menu.delete()
        messages.success(request, f'Menu "{nama}" telah dihapus.')
        return redirect('menu_list')
    return render(request, 'menu_confirm_delete.html', {'menu': menu})