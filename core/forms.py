from django import forms
from .models import Menu, PesanKontak


class MenuForm(forms.ModelForm):
    class Meta:
        model = Menu
        fields = ['nama', 'kategori', 'deskripsi', 'harga', 'level_pedas', 'gambar', 'tersedia']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: Sate Kambing Muda'}),
            'kategori': forms.Select(attrs={'class': 'form-control'}),
            'deskripsi': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'harga': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'level_pedas': forms.Select(attrs={'class': 'form-control'}),
            'gambar': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class PesanKontakForm(forms.ModelForm):
    class Meta:
        model = PesanKontak
        fields = ['nama', 'email', 'pesan']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama lengkap'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'nama@email.com'}),
            'pesan': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Tulis pertanyaan atau pemesanan...'}),
        }