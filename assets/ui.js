// Perilaku UI ringan untuk Belajar Data & HR (vanilla ES module, tanpa library).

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
      // Lanjut ke fallback di bawah bila clipboard API ditolak (mis. file://)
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
 * Menu navigasi utama di header untuk layar kecil (< 720px).
 */
function initSiteMenu() {
  const toggle = document.getElementById('site-menu-toggle');
  const nav = document.getElementById('site-nav');
  if (!toggle || !nav) return;

  const mq = window.matchMedia('(min-width: 720px)');

  const open = () => {
    if (nav.classList.contains('is-open') || mq.matches) return;
    nav.classList.add('is-open');
    toggle.setAttribute('aria-expanded', 'true');
    document.body.classList.add('is-menu-open');

    const firstLink = nav.querySelector('a[href]');
    if (firstLink) firstLink.focus();
  };

  const close = ({ restoreFocus = false } = {}) => {
    if (!nav.classList.contains('is-open')) return;
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('is-menu-open');
    if (restoreFocus) toggle.focus();
  };

  toggle.addEventListener('click', () => {
    if (nav.classList.contains('is-open')) {
      close();
    } else {
      open();
    }
  });

  nav.addEventListener('click', (event) => {
    if (event.target.closest('a')) close();
  });

  document.addEventListener('click', (event) => {
    if (!nav.classList.contains('is-open')) return;
    if (!nav.contains(event.target) && !toggle.contains(event.target)) {
      close();
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && nav.classList.contains('is-open')) {
      event.preventDefault();
      close({ restoreFocus: true });
    }
  });

  const handleResize = (e) => {
    if (e.matches) close();
  };
  if (typeof mq.addEventListener === 'function') {
    mq.addEventListener('change', handleResize);
  }
}

/**
 * Drawer daftar materi di halaman materi untuk layar < 1024px.
 */
function initLessonDrawer() {
  const toggle = document.getElementById('nav-toggle');
  const drawer = document.getElementById('course-drawer');
  const backdrop = document.getElementById('nav-backdrop');
  const closeBtn = document.getElementById('nav-close');
  if (!toggle || !drawer) return;

  const mq = window.matchMedia('(min-width: 1024px)');
  let isOpen = false;

  const outsideElements = [
    document.querySelector('.skip-link'),
    document.querySelector('.site-header'),
    document.querySelector('.lesson-toolbar'),
    document.querySelector('main'),
    document.querySelector('.site-footer'),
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

    const target = closeBtn || drawer.querySelector('.side-nav__link.is-current') || getFocusable(drawer)[0];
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

    if (event.key === 'Escape') {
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
 * Tombol Salin di setiap blok kode `.prose pre` (berguna untuk menyalin rumus Excel).
 */
function initCodeCopy() {
  const blocks = document.querySelectorAll('.prose pre');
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

    const wrapper = document.createElement('div');
    wrapper.className = 'code-block';
    pre.parentNode.insertBefore(wrapper, pre);
    wrapper.appendChild(pre);

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'code-copy';
    btn.textContent = 'Salin';
    btn.setAttribute('aria-label', 'Salin kode');
    wrapper.appendChild(btn);

    let resetTimer = 0;

    btn.addEventListener('click', async () => {
      const source = pre.querySelector('code') || pre;
      const raw = (source.textContent || '').replace(/\n$/, '');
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

initSiteMenu();
initLessonDrawer();
initCodeCopy();
