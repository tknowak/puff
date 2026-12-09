/* ==========================================================================
   PUFF – Poznań Ultimate Fun Frisbee | Interactive Behaviors
   Zero external dependencies. Accessible keyboard & mobile interactions.
   ========================================================================== */

(function () {
  'use strict';

  // 1. Sticky Header Scroll State
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => {
      header.classList.toggle('scrolled', window.scrollY > 18);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. Mobile Navigation Drawer
  const menuToggle = document.querySelector('.menu-toggle');
  const navLinks = document.querySelector('.nav-links');
  if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', () => {
      const expanded = menuToggle.getAttribute('aria-expanded') === 'true';
      menuToggle.setAttribute('aria-expanded', String(!expanded));
      navLinks.classList.toggle('is-open', !expanded);
    });

    navLinks.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        menuToggle.setAttribute('aria-expanded', 'false');
        navLinks.classList.remove('is-open');
      });
    });
  }

  // 3. Automatic Active Season Highlight (Oct–Mar = Winter/Hala, Apr–Sep = Summer/Cytadela)
  const seasonContainer = document.querySelector('[data-active-season-mode]');
  if (seasonContainer) {
    const mode = seasonContainer.getAttribute('data-active-season-mode') || 'auto';
    let activeSeason = mode;
    if (mode === 'auto') {
      const month = new Date().getMonth() + 1; // 1..12
      activeSeason = (month >= 4 && month <= 9) ? 'summer' : 'winter';
    }
    document.querySelectorAll('.season-card[data-season]').forEach((card) => {
      const isCurrent = card.getAttribute('data-season') === activeSeason;
      card.classList.toggle('is-active-season', isCurrent);
      const pill = card.querySelector('.season-status-pill');
      if (pill) {
        const activeLabel = pill.getAttribute('data-label-active');
        const standbyLabel = pill.getAttribute('data-label-standby');
        if (activeLabel && standbyLabel) {
          pill.textContent = isCurrent ? activeLabel : standbyLabel;
        }
      }
    });
  }

  // 4. Official PUFF Jersey Switcher (Blue Poznań Map vs. White)
  const jerseyImg = document.getElementById('jersey-showcase-img');
  const jerseyBtns = document.querySelectorAll('[data-jersey-src]');
  if (jerseyImg && jerseyBtns.length) {
    jerseyBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        jerseyBtns.forEach((b) => {
          b.classList.remove('active');
          b.setAttribute('aria-pressed', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-pressed', 'true');
        const nextSrc = btn.getAttribute('data-jersey-src');
        const nextAlt = btn.getAttribute('data-jersey-alt');
        if (nextSrc) jerseyImg.src = nextSrc;
        if (nextAlt) jerseyImg.alt = nextAlt;
      });
    });
  }

  // 5. Filterable Photo Gallery + Accessible Lightbox
  const filterBtns = document.querySelectorAll('.filter-btn[data-filter]');
  const galleryItems = Array.from(document.querySelectorAll('.gallery-item[data-category]'));

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const filter = btn.getAttribute('data-filter');
      filterBtns.forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      galleryItems.forEach((item) => {
        const cat = item.getAttribute('data-category');
        const show = filter === 'all' || cat === filter;
        item.hidden = !show;
      });
    });
  });

  const lightbox = document.getElementById('gallery-lightbox');
  const lightboxImg = document.getElementById('lightbox-img');
  const lightboxCaption = document.getElementById('lightbox-caption');
  let currentIndex = 0;

  function getVisibleItems() {
    return galleryItems.filter((item) => !item.hidden);
  }

  function showLightboxAt(index) {
    const visible = getVisibleItems();
    if (!visible.length || !lightbox || !lightboxImg) return;
    currentIndex = (index + visible.length) % visible.length;
    const item = visible[currentIndex];
    const fullSrc = item.getAttribute('data-full') || item.querySelector('img')?.src;
    const caption = item.getAttribute('data-caption') || '';
    lightboxImg.src = fullSrc;
    lightboxImg.alt = caption;
    if (lightboxCaption) lightboxCaption.textContent = caption;
    lightbox.hidden = false;
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    if (!lightbox || lightbox.hidden) return;
    lightbox.hidden = true;
    document.body.style.overflow = '';
  }

  galleryItems.forEach((item) => {
    item.addEventListener('click', () => {
      const visible = getVisibleItems();
      const idx = visible.indexOf(item);
      showLightboxAt(idx >= 0 ? idx : 0);
    });
  });

  if (lightbox) {
    lightbox.querySelector('.lightbox-close')?.addEventListener('click', closeLightbox);
    lightbox.querySelector('.lightbox-prev')?.addEventListener('click', () => showLightboxAt(currentIndex - 1));
    lightbox.querySelector('.lightbox-next')?.addEventListener('click', () => showLightboxAt(currentIndex + 1));
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox) closeLightbox();
    });
  }

  // 6. Smart Discord Join Modal (used until a direct discord.gg invite link is pasted into config)
  const discordModal = document.getElementById('discord-modal');
  const discordTriggers = document.querySelectorAll('[data-discord-trigger]');

  function closeDiscordModal() {
    if (!discordModal || discordModal.hidden) return;
    discordModal.hidden = true;
    document.body.style.overflow = '';
  }

  discordTriggers.forEach((trigger) => {
    trigger.addEventListener('click', (e) => {
      const href = trigger.getAttribute('href');
      if (!href || href === '#discord-join') {
        e.preventDefault();
        if (discordModal) {
          discordModal.hidden = false;
          document.body.style.overflow = 'hidden';
        }
      }
    });
  });

  if (discordModal) {
    discordModal.querySelector('.modal-close')?.addEventListener('click', closeDiscordModal);
    discordModal.addEventListener('click', (e) => {
      if (e.target === discordModal) closeDiscordModal();
    });

    const copyBtn = discordModal.querySelector('[data-copy-server]');
    if (copyBtn) {
      copyBtn.addEventListener('click', () => {
        const name = copyBtn.getAttribute('data-copy-server') || 'PUFF - Poznań Ultimate Fun Frisbee';
        const copiedLabel = copyBtn.getAttribute('data-copied-label') || 'Skopiowano!';
        const defaultLabel = copyBtn.getAttribute('data-default-label') || copyBtn.textContent;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(name).then(() => {
            copyBtn.textContent = copiedLabel;
            setTimeout(() => { copyBtn.textContent = defaultLabel; }, 2000);
          });
        }
      });
    }
  }

  // Global keyboard shortcuts for modals
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeLightbox();
      closeDiscordModal();
      if (menuToggle && navLinks && navLinks.classList.contains('is-open')) {
        menuToggle.setAttribute('aria-expanded', 'false');
        navLinks.classList.remove('is-open');
      }
    } else if (lightbox && !lightbox.hidden) {
      if (e.key === 'ArrowLeft') showLightboxAt(currentIndex - 1);
      if (e.key === 'ArrowRight') showLightboxAt(currentIndex + 1);
    }
  });
})();
