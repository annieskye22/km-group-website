(() => {
  const menuButton = document.querySelector('.menu-btn');
  const nav = document.querySelector('#main-nav');
  const menus = Array.from(nav.querySelectorAll('.nav-drop'));
  const closeMenus = (except) => menus.forEach(menu => { if (menu !== except) menu.open = false; });

  function setMobileMenu(open) {
    nav.classList.toggle('open', open);
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    if (!open) closeMenus();
  }

  menuButton.addEventListener('click', () => setMobileMenu(!nav.classList.contains('open')));
  menus.forEach(menu => menu.addEventListener('toggle', () => { if (menu.open) closeMenus(menu); }));
  document.addEventListener('click', event => {
    if (!event.target.closest('.nav-drop')) closeMenus();
    if (!event.target.closest('.site-head')) setMobileMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const open = menus.find(menu => menu.open);
    if (open) {
      open.open = false;
      open.querySelector('summary').focus();
    } else if (nav.classList.contains('open')) {
      setMobileMenu(false);
      menuButton.focus();
    }
  });
  matchMedia('(min-width:761px)').addEventListener('change', event => { if (event.matches) setMobileMenu(false); });

  const hero = document.querySelector('.energy-hero');
  if (hero) {
    const photos = Array.from(hero.querySelectorAll('.feature-photo'));
    const buttons = Array.from(hero.querySelectorAll('[data-label]'));
    const toggle = hero.querySelector('#rotation');
    const link = hero.querySelector('#feature-link');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let index = 0;
    let playing = !motion.matches;
    let timer;

    function show(next) {
      index = next;
      photos.forEach((photo, i) => photo.classList.toggle('current', i === index));
      buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
      hero.querySelector('#slide-count').firstChild.textContent = String(index + 1).padStart(2, '0') + ' ';
      link.href = buttons[index].dataset.url;
      hero.querySelector('#feature-name').textContent = buttons[index].dataset.label;
    }

    function schedule() {
      clearInterval(timer);
      if (playing && !document.hidden) timer = setInterval(() => show((index + 1) % photos.length), 2000);
      toggle.setAttribute('aria-label', playing ? 'Pause slideshow' : 'Play slideshow');
      toggle.firstElementChild.textContent = playing ? 'Ⅱ' : '▶';
    }

    buttons.forEach((button, i) => button.addEventListener('click', () => {
      playing = false;
      show(i);
      schedule();
    }));
    toggle.addEventListener('click', () => { playing = !playing; schedule(); });
    link.addEventListener('focus', () => { playing = false; schedule(); });
    link.addEventListener('pointerenter', () => clearInterval(timer));
    link.addEventListener('pointerleave', schedule);
    document.addEventListener('visibilitychange', schedule);
    motion.addEventListener('change', () => { playing = !motion.matches; schedule(); });
    schedule();
  }

  const filterButtons = Array.from(document.querySelectorAll('[data-filter]'));
  filterButtons.forEach(button => button.addEventListener('click', () => {
    const category = button.dataset.filter;
    filterButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    document.querySelectorAll('[data-category]').forEach(figure => {
      figure.hidden = category !== 'All' && figure.dataset.category !== category;
    });
  }));
  const dialog = document.querySelector('#lightbox');
  if (dialog) {
    document.querySelectorAll('.gallery-photo').forEach(button => button.addEventListener('click', () => {
      const photo = dialog.querySelector('#light-img');
      photo.src = button.dataset.image;
      photo.alt = button.dataset.caption;
      dialog.querySelector('#light-caption').textContent = button.dataset.caption;
      dialog.showModal();
    }));
    dialog.querySelector('.close-light').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
  }

  const form = document.querySelector('#enquiry');
  if (form) {
    const topic = new URLSearchParams(location.search).get('topic');
    if (Array.from(form.elements.topic.options).some(option => option.value === topic)) {
      form.elements.topic.value = topic;
    }
    form.addEventListener('submit', event => {
      event.preventDefault();
      const formData = new FormData(form);
      const body = formData.get('message').trim() + '\n\n' + formData.get('name').trim() + '\n' + formData.get('email').trim();
      const draft = form.getAttribute('action') + '?subject=' + encodeURIComponent(formData.get('topic')) + '&body=' + encodeURIComponent(body);
      document.querySelector('#draft-status').textContent = 'If your email app did not open, email info@kmgroupltd.ng or call the office. Your message is still here.';
      location.href = draft;
    });
  }
})();
