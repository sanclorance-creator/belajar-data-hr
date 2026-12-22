// Perilaku UI untuk Belajar Data & HR (vanilla ES module, tanpa library).

const FOCUSABLE_SELECTOR = [
  'a[href]',
  'button:not([disabled])',
  'input:not([disabled])',
  'select:not([disabled])',
  'textarea:not([disabled])',
  '[tabindex]:not([tabindex="-1"])',
].join(', ');

function getFocusable(container) {
  return Array.from(container.querySelectorAll(FOCUSABLE_SELECTOR)).filter(
    (el) => !el.hasAttribute('hidden') && el.offsetParent !== null
  );
}

async function copyText(text, restoreEl) {
  if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch {
      // Lanjut ke fallback bila clipboard API ditolak (mis. file://)
    }
  }

  const prevFocus =
    restoreEl || (document.activeElement instanceof HTMLElement ? document.activeElement : null);
  const area = document.createElement('textarea');
  area.value = text;
  area.setAttribute('readonly', '');
  area.style.position = 'fixed';
  area.style.top = '-9999px';
  area.style.left = '-9999px';
  document.body.appendChild(area);
  area.focus({ preventScroll: true });
  area.select();
  area.setSelectionRange(0, area.value.length);

  let ok = false;
  try {
    ok = document.execCommand('copy');
  } catch {
    ok = false;
  }
  document.body.removeChild(area);
  if (prevFocus && typeof prevFocus.focus === 'function') {
    prevFocus.focus({ preventScroll: true });
  }
  return ok;
}

/**
 * Tandai tautan navigasi utama di sidebar sesuai data-page pada <body>
 * (terutama untuk kunci-jawaban yang memakai layout.html).
 */
function initActiveAppNav() {
  const page = document.body.dataset.page;
  if (!page) return;
  const links = document.querySelectorAll('.app-nav__link[data-nav], .menu__link[data-nav]');
  links.forEach((link) => {
    if (link.dataset.nav === page) {
      link.classList.add('is-active');
      link.setAttribute('aria-current', 'page');
    }
  });
}

/**
 * Drawer navigasi di layar < 1024px untuk semua halaman.
 */
function initDrawer() {
  const toggle = document.getElementById('nav-toggle');
  const drawer = document.getElementById('course-drawer');
  const backdrop = document.getElementById('nav-backdrop');
  const closeBtn = document.getElementById('nav-close');
  if (!toggle || !drawer) return;

  // Di halaman umum daftar materi selalu berupa laci; di halaman materi menempel di kiri mulai 1024px.
  const mq = window.matchMedia(document.body.dataset.jenis === 'materi' ? '(min-width: 1024px)' : '(min-width: 99999px)');
  let isOpen = false;

  const workspace = document.querySelector('.app-workspace');
  const outsideElements = [
    document.querySelector('.skip-link'),
    workspace || document.querySelector('main'),
  ].filter((el) => el && !el.contains(drawer));

  const setOutsideInert = (active) => {
    outsideElements.forEach((el) => {
      el.inert = active;
      if (active) {
        el.setAttribute('inert', '');
      } else {
        el.removeAttribute('inert');
      }
    });
  };

  const open = () => {
    if (isOpen || mq.matches) return;
    isOpen = true;
    drawer.classList.add('is-open');
    if (backdrop) backdrop.hidden = false;
    toggle.setAttribute('aria-expanded', 'true');
    document.body.classList.add('is-drawer-open');
    setOutsideInert(true);

    const target =
      closeBtn ||
      drawer.querySelector('.side-nav__link.is-current') ||
      drawer.querySelector('.app-nav__link.is-active') ||
      getFocusable(drawer)[0];
    if (target) target.focus();
  };

  const close = ({ restoreFocus = false } = {}) => {
    if (!isOpen) return;
    isOpen = false;
    drawer.classList.remove('is-open');
    if (backdrop) backdrop.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('is-drawer-open');
    setOutsideInert(false);
    if (restoreFocus && !mq.matches) toggle.focus();
  };

  toggle.addEventListener('click', () => {
    if (isOpen) {
      close({ restoreFocus: true });
    } else {
      open();
    }
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', () => close({ restoreFocus: true }));
  }

  if (backdrop) {
    backdrop.addEventListener('click', () => close({ restoreFocus: true }));
  }

  drawer.addEventListener('click', (event) => {
    const link = event.target.closest('a');
    if (!isOpen || !link) return;
    const isDownload = link.hasAttribute('download') || link.classList.contains('sidebar__download');
    close({ restoreFocus: isDownload });
  });

  document.addEventListener('keydown', (event) => {
    if (!isOpen) return;

    if (event.key === 'Escape' && !event.defaultPrevented) {
      event.preventDefault();
      close({ restoreFocus: true });
      return;
    }

    if (event.key === 'Tab') {
      const focusable = getFocusable(drawer);
      if (focusable.length === 0) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];

      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });

  const handleResize = (e) => {
    if (e.matches) close({ restoreFocus: false });
  };
  if (typeof mq.addEventListener === 'function') {
    mq.addEventListener('change', handleResize);
  }
}

/**
 * Filter modul di sidebar dengan pintasan `/` dan bersihkan dengan `Escape`.
 */
function initModuleFilter() {
  const input = document.getElementById('module-filter');
  const sideNav = document.querySelector('#course-drawer .side-nav') || document.querySelector('.side-nav');
  if (!input || !sideNav) return;

  const emptyEl = document.getElementById('module-filter-empty');
  const field = input.closest('.search-field');
  const lists = Array.from(sideNav.querySelectorAll('.side-nav__list'));
  const mqDesktop = window.matchMedia(document.body.dataset.jenis === 'materi' ? '(min-width: 1024px)' : '(min-width: 99999px)');

  const applyFilter = () => {
    const q = input.value.trim().toLowerCase();
    if (field) field.classList.toggle('has-value', q.length > 0);

    let totalVisible = 0;
    lists.forEach((list) => {
      const head = list.previousElementSibling;
      const groupMatch = !!q && !!head && head.classList.contains('side-nav__group') &&
        (head.querySelector('.side-nav__group-name')?.textContent || '').toLowerCase().includes(q);
      const items = Array.from(list.children).filter((el) => el.tagName === 'LI');
      let groupVisible = 0;

      items.forEach((li) => {
        const link = li.querySelector('.side-nav__link');
        const text = (link ? link.textContent : li.textContent || '').toLowerCase();
        const match = !q || groupMatch || text.includes(q);
        li.hidden = !match;
        if (match) groupVisible += 1;
      });

      const prev = list.previousElementSibling;
      const group = prev && prev.classList.contains('side-nav__group') ? prev : null;
      list.hidden = groupVisible === 0;
      if (group) group.hidden = groupVisible === 0;
      totalVisible += groupVisible;
    });

    if (emptyEl) {
      emptyEl.hidden = totalVisible > 0 || q === '';
    }
  };

  input.addEventListener('input', applyFilter);
  input.addEventListener('search', applyFilter);

  input.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape') return;
    if (input.value !== '') {
      event.preventDefault();
      event.stopPropagation();
      input.value = '';
      applyFilter();
    } else if (mqDesktop.matches) {
      event.preventDefault();
      input.blur();
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.key !== '/' || event.ctrlKey || event.metaKey || event.altKey || event.defaultPrevented) {
      return;
    }
    const target = event.target;
    if (target instanceof Element && target.closest('input, textarea, select, [contenteditable]')) {
      return;
    }
    if (!mqDesktop.matches && !document.body.classList.contains('is-drawer-open')) {
      return;
    }
    if (input.offsetParent === null) return;

    event.preventDefault();
    input.focus();
    input.select();
  });

  // Pastikan tautan modul aktif terlihat di dalam area scroll sidebar
  const scrollBox = document.querySelector('.sidebar__scroll');
  const currentLink = sideNav.querySelector('.side-nav__link.is-current');
  if (scrollBox && currentLink && mqDesktop.matches) {
    const boxRect = scrollBox.getBoundingClientRect();
    const linkRect = currentLink.getBoundingClientRect();
    if (linkRect.top < boxRect.top || linkRect.bottom > boxRect.bottom) {
      currentLink.scrollIntoView({ block: 'center', behavior: 'auto' });
    }
  }
}

/**
 * Bar progres baca 2px + sisa waktu baca + tautan cepat ke kuis (halaman materi).
 */
function initReadingProgress() {
  const quizLink = document.getElementById('topbar-quiz-link');
  if (quizLink) {
    quizLink.hidden = !document.getElementById('kuis');
  }

  const prose = document.querySelector('.prose');
  const bar = document.getElementById('read-progress-bar');
  const readingEl = document.getElementById('reading-time');
  if (!prose || (!bar && !readingEl)) return;

  const rawMinutes = document.body.dataset.minutes;
  const totalMinutes = rawMinutes ? Number(rawMinutes) : NaN;
  const hasMinutes = Number.isFinite(totalMinutes) && totalMinutes > 0;

  if (readingEl) {
    readingEl.hidden = !hasMinutes;
  }

  const topbar = document.querySelector('.topbar');
  let rafId = 0;

  const update = () => {
    rafId = 0;
    const rect = prose.getBoundingClientRect();
    const proseTop = rect.top + window.scrollY;
    const proseHeight = prose.offsetHeight;
    const topbarH = topbar ? topbar.offsetHeight : 54;

    const start = Math.max(0, proseTop - topbarH - 16);
    const end = Math.max(start + 1, proseTop + proseHeight - window.innerHeight * 0.8);
    const progress = Math.min(1, Math.max(0, (window.scrollY - start) / (end - start)));

    if (bar) {
      bar.style.transform = `scaleX(${progress.toFixed(4)})`;
    }

    if (readingEl && hasMinutes) {
      const remaining = Math.max(1, Math.ceil(totalMinutes * (1 - progress)));
      const label = `± ${remaining} menit lagi`;
      if (readingEl.textContent !== label) {
        readingEl.textContent = label;
      }
    }
  };

  const schedule = () => {
    if (!rafId) {
      rafId = window.requestAnimationFrame(update);
    }
  };

  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule, { passive: true });
  update();
}

/**
 * Daftar isi "Di halaman ini": lipat di < 1280px, sorot bagian aktif + indikator garis biru.
 */
function initToc() {
  const shell = document.getElementById('toc-shell');
  const toggle = document.getElementById('toc-toggle');
  const toc = shell ? shell.querySelector('.toc') : document.querySelector('.toc');

  if (shell && !toc) {
    shell.hidden = true;
    return;
  }
  if (!toc) return;

  const mqWide = window.matchMedia('(min-width: 1280px)');
  const list = toc.querySelector('.toc__list');
  const links = Array.from(toc.querySelectorAll('.toc__link[href^="#"]'));

  if (shell && toggle) {
    shell.classList.add('is-collapsible');
    toggle.setAttribute('aria-expanded', 'false');

    const setOpen = (open) => {
      shell.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      if (open) {
        window.requestAnimationFrame(() => updateIndicator());
      }
    };

    toggle.addEventListener('click', () => {
      setOpen(!shell.classList.contains('is-open'));
    });

    toc.addEventListener('click', (event) => {
      if (!mqWide.matches && event.target.closest('.toc__link')) {
        setOpen(false);
      }
    });
  }

  if (!list || !links.length) return;

  const entries = links
    .map((link) => {
      const id = link.getAttribute('href').slice(1);
      const target = id ? document.getElementById(id) : null;
      return target ? { id, link, target } : null;
    })
    .filter(Boolean);

  if (!entries.length) return;

  const indicator = document.createElement('span');
  indicator.className = 'toc__indicator';
  indicator.setAttribute('aria-hidden', 'true');
  list.appendChild(indicator);

  let activeId = '';
  const rail = toc.closest('.lesson-rail');

  const ensureActiveVisible = (link) => {
    if (!rail || !link || !mqWide.matches) return;
    if (rail.scrollHeight <= rail.clientHeight || link.offsetParent === null) return;
    const pad = 12;
    const railRect = rail.getBoundingClientRect();
    const linkRect = link.getBoundingClientRect();
    if (linkRect.top < railRect.top + pad) {
      rail.scrollTop += linkRect.top - (railRect.top + pad);
    } else if (linkRect.bottom > railRect.bottom - pad) {
      rail.scrollTop += linkRect.bottom - (railRect.bottom - pad);
    }
  };

  const updateIndicator = () => {
    const activeEntry = entries.find((item) => item.id === activeId);
    if (!activeEntry || list.offsetParent === null) {
      indicator.style.opacity = '0';
      return;
    }
    const listRect = list.getBoundingClientRect();
    const linkRect = activeEntry.link.getBoundingClientRect();
    const top = Math.max(0, linkRect.top - listRect.top);
    indicator.style.transform = `translateY(${Math.round(top)}px)`;
    indicator.style.height = `${Math.round(linkRect.height)}px`;
    indicator.style.opacity = '1';
  };

  const setActive = (id, forceIndicator = false) => {
    if (!id) return;
    if (id === activeId) {
      if (forceIndicator) updateIndicator();
      return;
    }
    activeId = id;
    let activeLink = null;
    entries.forEach((item) => {
      const match = item.id === id;
      item.link.classList.toggle('is-active', match);
      if (match) {
        item.link.setAttribute('aria-current', 'true');
        activeLink = item.link;
      } else {
        item.link.removeAttribute('aria-current');
      }
    });
    updateIndicator();
    ensureActiveVisible(activeLink);
  };

  const topbar = document.querySelector('.topbar');
  let rafId = 0;
  let pendingForce = false;

  const pickActiveFromScroll = (forceIndicator = false) => {
    rafId = 0;
    const force = pendingForce || forceIndicator;
    pendingForce = false;
    const topbarH = topbar ? topbar.offsetHeight : 54;
    const threshold = topbarH + 44;

    const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
    const atBottom = maxScroll > 36 && window.scrollY >= maxScroll - 36;
    if (atBottom) {
      setActive(entries[entries.length - 1].id, force);
      return;
    }

    let current = entries[0].id;
    for (const item of entries) {
      if (item.target.getBoundingClientRect().top <= threshold) {
        current = item.id;
      } else {
        break;
      }
    }
    setActive(current, force);
  };

  const schedulePick = (forceIndicator = false) => {
    pendingForce = pendingForce || forceIndicator;
    if (rafId) return;
    rafId = window.requestAnimationFrame(() => pickActiveFromScroll());
  };

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      () => schedulePick(false),
      { rootMargin: '-64px 0px -65% 0px', threshold: [0, 1] }
    );
    entries.forEach((item) => observer.observe(item.target));
  }

  window.addEventListener('scroll', () => schedulePick(false), { passive: true });
  window.addEventListener('resize', () => schedulePick(true), { passive: true });
  window.addEventListener('hashchange', () => schedulePick(true));

  if (typeof mqWide.addEventListener === 'function') {
    mqWide.addEventListener('change', () => schedulePick(true));
  }

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => updateIndicator()).catch(() => {});
  }

  pickActiveFromScroll(true);
}

/**
 * Header tipis + tombol Salin di setiap blok kode `.prose pre`.
 */
function initCodeCopy() {
  const blocks = Array.from(document.querySelectorAll('.prose pre')).filter((pre) => !pre.closest('.lab, .py__hasil'));
  if (!blocks.length) return;

  const status = document.createElement('div');
  status.className = 'sr-only';
  status.setAttribute('role', 'status');
  status.setAttribute('aria-live', 'polite');
  status.setAttribute('aria-atomic', 'true');
  document.body.appendChild(status);

  let statusTimer = 0;
  const announce = (message) => {
    if (statusTimer) {
      window.clearTimeout(statusTimer);
      statusTimer = 0;
    }
    if (status.textContent === message) {
      status.textContent = '';
      statusTimer = window.setTimeout(() => {
        status.textContent = message;
        statusTimer = 0;
      }, 20);
    } else {
      status.textContent = message;
    }
  };

  blocks.forEach((pre) => {
    if (pre.parentElement && pre.parentElement.classList.contains('code-block')) {
      return;
    }

    const source = pre.querySelector('code') || pre;
    const rawTrimmed = (source.textContent || '').trimStart();
    const isFormula = rawTrimmed.startsWith('=');

    const wrapper = document.createElement('div');
    wrapper.className = 'code-block';

    const head = document.createElement('div');
    head.className = 'code-block__head';

    const label = document.createElement('span');
    label.className = isFormula ? 'code-block__lang code-block__lang--formula' : 'code-block__lang';
    const lang = /language-(\w+)/.exec(source.className)?.[1];
    label.textContent = isFormula ? 'Rumus' : { sql: 'SQL', python: 'Python' }[lang] || 'Teks';

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'code-copy';
    btn.textContent = 'Salin';
    btn.setAttribute('aria-label', isFormula ? 'Salin rumus' : 'Salin kode');

    head.append(label, btn);
    pre.parentNode.insertBefore(wrapper, pre);
    wrapper.append(head, pre);

    let resetTimer = 0;

    btn.addEventListener('click', async () => {
      const currentSource = pre.querySelector('code') || pre;
      const raw = (currentSource.textContent || '').replace(/\n$/, '');
      const ok = await copyText(raw, btn);

      if (resetTimer) window.clearTimeout(resetTimer);
      if (ok) {
        btn.textContent = 'Tersalin';
        btn.classList.add('is-copied');
        announce('Tersalin');
      } else {
        btn.textContent = 'Gagal menyalin';
        btn.classList.remove('is-copied');
        announce('Gagal menyalin');
      }

      resetTimer = window.setTimeout(() => {
        btn.textContent = 'Salin';
        btn.classList.remove('is-copied');
        status.textContent = '';
        resetTimer = 0;
      }, 1500);
    });
  });
}

/** Tombol mode gelap/terang. Pilihan disimpan di perangkat. */
function initTema() {
  const btn = document.getElementById('tema');
  if (!btn) return;
  const root = document.documentElement;
  const sync = () => btn.setAttribute('aria-pressed', String(root.dataset.tema === 'gelap'));
  btn.addEventListener('click', () => {
    if (root.dataset.tema === 'gelap') delete root.dataset.tema;
    else root.dataset.tema = 'gelap';
    try { localStorage.setItem('bdh:tema', root.dataset.tema || 'terang'); } catch { /* mode privat */ }
    sync();
  });
  sync();
}

initTema();
initActiveAppNav();
initDrawer();
initModuleFilter();
initReadingProgress();
initToc();
initCodeCopy();
