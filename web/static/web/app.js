/**
 * DYS - Apple Design Micro-interactions & Client Behaviors
 * Clean, pure light theme default with instant copy and auto-grow input.
 */

document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initTextareaAutoGrow();
  initPresets();
  initCopyButtons();
  initFormSubmitFeedback();
  initHistoryFilter();
});

/* ----------------- 1. Theme Management ----------------- */
function initTheme() {
  const themeToggleBtn = document.getElementById('theme-toggle');
  const storedTheme = localStorage.getItem('dys-theme');

  // Default to light unless user explicitly saved 'dark'
  if (storedTheme === 'dark') {
    document.documentElement.setAttribute('data-theme', 'dark');
  } else {
    document.documentElement.setAttribute('data-theme', 'light');
  }

  updateThemeIcon();

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
      const currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
      const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';

      document.documentElement.setAttribute('data-theme', nextTheme);
      localStorage.setItem('dys-theme', nextTheme);
      updateThemeIcon();
    });
  }
}

function updateThemeIcon() {
  const themeIcon = document.getElementById('theme-icon');
  if (!themeIcon) return;

  const currentTheme = document.documentElement.getAttribute('data-theme');
  if (currentTheme === 'dark') {
    themeIcon.textContent = '🌙';
  } else {
    themeIcon.textContent = '☀️';
  }
}

/* ----------------- 2. Auto-Growing Textarea ----------------- */
function initTextareaAutoGrow() {
  const textarea = document.querySelector('textarea[name="event"]');
  if (!textarea) return;

  const autoResize = () => {
    textarea.style.height = 'auto';
    textarea.style.height = Math.max(110, textarea.scrollHeight) + 'px';
  };

  textarea.addEventListener('input', autoResize);
  setTimeout(autoResize, 50);
}

/* ----------------- 3. Fast Scenario Presets ----------------- */
const PRESETS = {
  itiraz: {
    event: '4. periyodun son dakikasında, A takımı oyuncusu faul çalınması üzerine hakeme doğru yürüyüp yüksek sesle itiraz etti ve elinin tersiyle topu tribüne fırlattı. Yedek kulübesinden antrenör de sahaya girdi.',
    periyot: '4. periyot 00:45',
    kisi: 'oyuncu ve antrenör',
    onceki_ceza: 'aynı maçta 1 teknik faul'
  },
  kavga: {
    event: '3. periyotta ribaund mücadelesi sonrasında A takımı oyuncusu, B takımı oyuncusuna topsuz alanda kasten sert dirsek atıp yere düşürdü. Karşılıklı itişme başladı.',
    periyot: '3. periyot 04:12',
    kisi: 'oyuncular',
    onceki_ceza: ''
  },
  sure: {
    event: 'Maçın son hücumunda şut saati ve periyot kornası çalarken top çembere yöneldi. Top havadayken elden çıkış anı ve süre bitimi konusunda itiraz edildi.',
    periyot: '4. periyot 00:01',
    kisi: 'takım kaptanı ve antrenör',
    onceki_ceza: ''
  },
  disiplin: {
    event: 'Müsabaka bitiminde soyunma odası koridorlarında antrenör, hakem heyetine yönelik hakaret ve tehdit içeren ifadeler kullandı, hakemler tarafından rapor tutuldu.',
    periyot: 'Maç sonu',
    kisi: 'başantrenör',
    onceki_ceza: 'diskalifiye faul'
  }
};

function initPresets() {
  const presetChips = document.querySelectorAll('.preset-chip');
  const eventTextarea = document.querySelector('textarea[name="event"]');
  const periyotInput = document.querySelector('input[name="periyot"]');
  const kisiInput = document.querySelector('input[name="kisi"]');
  const cezaInput = document.querySelector('input[name="onceki_ceza"]');
  const extrasDetails = document.querySelector('.extras');

  if (!presetChips.length || !eventTextarea) return;

  presetChips.forEach(chip => {
    chip.addEventListener('click', (e) => {
      e.preventDefault();
      const presetKey = chip.getAttribute('data-preset');
      const data = PRESETS[presetKey];

      if (!data) return;

      eventTextarea.value = data.event;
      if (periyotInput && data.periyot) periyotInput.value = data.periyot;
      if (kisiInput && data.kisi) kisiInput.value = data.kisi;
      if (cezaInput && data.onceki_ceza) cezaInput.value = data.onceki_ceza;

      if (extrasDetails && (data.periyot || data.kisi || data.onceki_ceza)) {
        extrasDetails.open = true;
      }

      eventTextarea.dispatchEvent(new Event('input'));
      eventTextarea.focus();
      eventTextarea.setSelectionRange(eventTextarea.value.length, eventTextarea.value.length);
    });
  });
}

/* ----------------- 4. Tactile Copy to Clipboard ----------------- */
function initCopyButtons() {
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.btn-copy');
    if (!btn) return;

    e.preventDefault();
    const textToCopy = btn.getAttribute('data-copy') || '';
    if (!textToCopy) return;

    navigator.clipboard.writeText(textToCopy).then(() => {
      const originalHtml = btn.innerHTML;
      btn.innerHTML = '<span style="color: var(--ok); font-weight:600;">✓ Kopyalandı</span>';
      btn.classList.add('copied');

      setTimeout(() => {
        btn.innerHTML = originalHtml;
        btn.classList.remove('copied');
      }, 1800);
    }).catch(err => {
      console.warn('Panoya kopyalama başarısız:', err);
    });
  });
}

/* ----------------- 5. Form Submission Spring Feedback ----------------- */
function initFormSubmitFeedback() {
  const form = document.querySelector('form');
  if (!form) return;

  form.addEventListener('submit', () => {
    const submitBtn = form.querySelector('button[type="submit"]');
    if (!submitBtn) return;

    const textarea = form.querySelector('textarea[name="event"]');
    if (textarea && textarea.value.trim().length < 15) {
      return;
    }

    submitBtn.classList.add('is-loading');
    submitBtn.innerHTML = `
      <span class="apple-spinner" aria-hidden="true"></span>
      <span>Değerlendiriliyor…</span>
    `;
    submitBtn.style.pointerEvents = 'none';
    submitBtn.style.opacity = '0.85';
  });
}

/* ----------------- 6. Live History Filter ----------------- */
function initHistoryFilter() {
  const searchInput = document.getElementById('history-search');
  const table = document.querySelector('table.status');
  if (!searchInput || !table) return;

  searchInput.addEventListener('input', (e) => {
    const query = e.target.value.toLowerCase().trim();
    const rows = table.querySelectorAll('tbody tr');

    rows.forEach(row => {
      const text = row.textContent.toLowerCase();
      if (text.includes(query)) {
        row.style.display = '';
      } else {
        row.style.display = 'none';
      }
    });
  });
}
