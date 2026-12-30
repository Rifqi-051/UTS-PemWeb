document.addEventListener('DOMContentLoaded', () => {
  const navToggle = document.getElementById('nav-toggle');
  const navMenu = document.getElementById('nav-menu');
  if (navToggle && navMenu) {
    navToggle.addEventListener('click', () => navMenu.classList.toggle('open'));
  }

  const formatter = new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    maximumFractionDigits: 0,
  });
  document.querySelectorAll('.harga[data-harga]').forEach((el) => {
    const nilai = Number(el.dataset.harga);
    if (!Number.isNaN(nilai)) el.textContent = formatter.format(nilai);
  });

  const filterBtns = document.querySelectorAll('.filter-btn');
  const searchInput = document.getElementById('menu-search');
  const menuCards = document.querySelectorAll('.menu-card');
  const emptyMsg = document.getElementById('empty-filter-msg');
  let activeFilter = document.querySelector('.filter-btn.active')?.dataset.filter || 'all';

  const applyFilter = () => {
    const query = (searchInput?.value || '').trim().toLowerCase();
    let visibleCount = 0;

    menuCards.forEach((card) => {
      const matchKat = activeFilter === 'all' || card.dataset.kategori === activeFilter;
      const matchText =
        !query ||
        card.dataset.nama.includes(query) ||
        card.dataset.deskripsi.includes(query);
      const show = matchKat && matchText;
      card.style.display = show ? '' : 'none';
      if (show) visibleCount++;
    });

    if (emptyMsg) emptyMsg.hidden = !(menuCards.length > 0 && visibleCount === 0);
  };

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      filterBtns.forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      activeFilter = btn.dataset.filter;
      applyFilter();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', applyFilter);
  }

  const modal = document.getElementById('lightbox-modal');
  const modalImg = document.getElementById('lightbox-img');
  const modalCaption = document.getElementById('lightbox-caption');
  const modalClose = document.getElementById('lightbox-close');

  document.querySelectorAll('.galeri-item img').forEach((img) => {
    img.addEventListener('click', () => {
      modalImg.src = img.src;
      modalCaption.textContent = img.dataset.caption || img.alt;
      modal.classList.add('open');
      modal.setAttribute('aria-hidden', 'false');
    });
  });

  const closeModal = () => {
    modal?.classList.remove('open');
    modal?.setAttribute('aria-hidden', 'true');
  };

  modalClose?.addEventListener('click', closeModal);
  modal?.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeModal();
  });

  const kontakForm = document.getElementById('kontak-form');
  const kontakError = document.getElementById('kontak-error');
  if (kontakForm) {
    kontakForm.addEventListener('submit', (e) => {
      const nama = kontakForm.querySelector('#id_nama')?.value.trim();
      const email = kontakForm.querySelector('#id_email')?.value.trim();
      const pesan = kontakForm.querySelector('#id_pesan')?.value.trim();
      const emailValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email || '');

      if (!nama || !emailValid || !pesan) {
        e.preventDefault();
        kontakError.textContent = 'Pastikan nama, alamat email yang valid, dan pesan sudah terisi.';
      } else {
        kontakError.textContent = '';
      }
    });
  }

  document.querySelectorAll('.alert').forEach((alert) => {
    alert.querySelector('.alert-close')?.addEventListener('click', () => alert.remove());
    setTimeout(() => alert.remove(), 5000);
  });
});