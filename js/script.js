// ============ Config ============
const CONTACT_EMAIL = 'me@amrita.bd';

// ============ Conversion event tracking ============
// IMPORTANT: Cloudflare Web Analytics measures pageviews only — it has no custom
// event API, so these calls are recorded by nothing today. They are wired up and
// vendor-neutral on purpose: adding Umami or Plausible later (both cookieless and
// both support custom events) makes every event below start reporting with no
// further code changes. Unknown analytics = silent no-op, never an error.
function track(event, props) {
  try {
    if (window.umami && typeof window.umami.track === 'function') {
      window.umami.track(event, props);
    }
    if (typeof window.plausible === 'function') {
      window.plausible(event, props ? { props } : undefined);
    }
    if (typeof window.gtag === 'function') {
      window.gtag('event', event, props || {});
    }
  } catch (err) {
    /* analytics must never break the page */
  }
}

// The five actions that actually indicate the site is working.
document.addEventListener('click', (e) => {
  const link = e.target.closest('a');
  if (!link) return;
  const href = link.getAttribute('href') || '';

  if (href.includes('upwork.com')) track('click_upwork', { from: link.className || 'link' });
  else if (href.includes('fiverr.com')) track('click_fiverr', { from: link.className || 'link' });
  else if (href.startsWith('mailto:')) track('click_email');
  else if (href === '#order-form') track('click_start_order', { from: link.textContent.trim().slice(0, 30) });
});

// ============ Header scroll state ============
const header = document.getElementById('header');
function onScroll() {
  header.classList.toggle('scrolled', window.scrollY > 12);
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// ============ Mobile nav ============
const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');
navToggle.addEventListener('click', () => {
  const isOpen = navLinks.classList.toggle('open');
  navToggle.setAttribute('aria-expanded', String(isOpen));
});
navLinks.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    navLinks.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
  });
});

// ============ Reveal on scroll ============
const revealEls = document.querySelectorAll('.reveal');
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in-view');
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 }
);
revealEls.forEach((el) => revealObserver.observe(el));

// ============ Stat counters ============
// This script tag sits at the end of <body>, so the DOM (including these
// stat elements) is already parsed by the time this file runs — no need to
// wait on window 'load', which can stall on slow-loading subresources like
// the portfolio's embedded iframe.
const statNums = document.querySelectorAll('.stat-num[data-count]');
setTimeout(() => statNums.forEach((el) => animateCount(el)), 200);

function animateCount(el) {
  const target = parseInt(el.dataset.count, 10);
  const prefix = el.dataset.prefix || '';
  const suffix = el.dataset.suffix || '';
  const duration = 1200;
  const start = performance.now();

  function frame(now) {
    const progress = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const value = Math.round(target * eased);
    el.textContent = `${prefix}${value.toLocaleString()}${suffix}`;
    if (progress < 1) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

// ============ Hero showreel ============
// Click-to-play: preload="none" keeps the video off the initial page load, so
// visitors only spend the bandwidth if they actually want to watch.
const promoShell = document.getElementById('promoShell');
const promoVideo = document.getElementById('promoVideo');
const promoSource = document.getElementById('promoSource');
const promoPlay = document.getElementById('promoPlay');

const PROMO = {
  wide: { src: 'assets/promo.mp4', poster: 'assets/promo-poster.webp' },
  tall: { src: 'assets/promo-vertical.mp4', poster: 'assets/promo-poster-vertical.webp' },
};

const narrowScreen = window.matchMedia('(max-width: 680px)');

// Only the poster and the shape change here. The video file itself is picked
// in the click handler: swapping the source and calling load() up front made
// phones download the whole vertical video on page load.
let promoCut = PROMO.wide;

function selectPromoCut() {
  if (!promoVideo.paused) return; // never swap mid-playback
  promoCut = narrowScreen.matches ? PROMO.tall : PROMO.wide;
  if (promoVideo.getAttribute('poster') !== promoCut.poster) {
    promoVideo.setAttribute('poster', promoCut.poster);
  }
  promoShell.classList.toggle('is-vertical', narrowScreen.matches);
}

selectPromoCut();
narrowScreen.addEventListener('change', selectPromoCut);

promoPlay.addEventListener('click', () => {
  track('play_showreel');
  if (promoSource.getAttribute('src') !== promoCut.src) {
    promoSource.setAttribute('src', promoCut.src);
    promoVideo.load();
  }
  promoShell.classList.add('is-playing');
  promoVideo.controls = true;
  const started = promoVideo.play();
  if (started) {
    started.catch(() => {
      // Autoplay policy or decode failure — put the poster back rather than
      // leaving the visitor staring at a dead frame.
      promoShell.classList.remove('is-playing');
      promoVideo.controls = false;
    });
  }
});

promoVideo.addEventListener('ended', () => {
  promoShell.classList.remove('is-playing');
  promoVideo.controls = false;
  promoVideo.currentTime = 0;
});

// ============ Before/After compare slider ============
const compareSlider = document.getElementById('compareSlider');
const compareBefore = document.getElementById('compareBefore');
const compareHandle = document.getElementById('compareHandle');

let comparePct = 50;

function applyComparePct(pct) {
  comparePct = Math.min(Math.max(pct, 0), 100);
  compareBefore.style.clipPath = `inset(0 ${100 - comparePct}% 0 0)`;
  compareHandle.style.left = `${comparePct}%`;
  const rounded = Math.round(comparePct);
  compareSlider.setAttribute('aria-valuenow', String(rounded));
  compareSlider.setAttribute('aria-valuetext', `${rounded}% raw footage shown`);
}

function setComparePosition(clientX) {
  const rect = compareSlider.getBoundingClientRect();
  applyComparePct(((clientX - rect.left) / rect.width) * 100);
}

// Keyboard support — arrows nudge, Home/End jump to either extreme.
compareSlider.addEventListener('keydown', (e) => {
  const step = e.shiftKey ? 10 : 5;
  const actions = {
    ArrowLeft: () => applyComparePct(comparePct - step),
    ArrowDown: () => applyComparePct(comparePct - step),
    ArrowRight: () => applyComparePct(comparePct + step),
    ArrowUp: () => applyComparePct(comparePct + step),
    Home: () => applyComparePct(0),
    End: () => applyComparePct(100),
  };
  if (actions[e.key]) {
    e.preventDefault();
    actions[e.key]();
  }
});

let isDraggingCompare = false;

compareSlider.addEventListener('pointerdown', (e) => {
  isDraggingCompare = true;
  compareSlider.setPointerCapture(e.pointerId);
  setComparePosition(e.clientX);
});
compareSlider.addEventListener('pointermove', (e) => {
  if (!isDraggingCompare) return;
  setComparePosition(e.clientX);
});
compareSlider.addEventListener('pointerup', (e) => {
  isDraggingCompare = false;
  compareSlider.releasePointerCapture(e.pointerId);
});
compareSlider.addEventListener('pointerleave', () => {
  isDraggingCompare = false;
});

// ============ Timeline scroll progress ============
const timelineSteps = document.querySelectorAll('.timeline-step');
const timelineProgress = document.getElementById('timelineProgress');

if (timelineSteps.length) {
  const timelineObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) entry.target.classList.add('in-view');
      });
      const lastInView = Array.from(timelineSteps).filter((s) => s.classList.contains('in-view')).length;
      const pct = (lastInView / timelineSteps.length) * 100;
      timelineProgress.style.height = `${pct}%`;
    },
    { threshold: 0.4, rootMargin: '0px 0px -10% 0px' }
  );
  timelineSteps.forEach((step) => timelineObserver.observe(step));
}

// ============ Featured sample: click to load the player ============
const featuredVideo = document.getElementById('featuredVideo');
if (featuredVideo) {
  featuredVideo.addEventListener('click', (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    const holder = document.createElement('div');
    holder.className = 'video-embed';
    const frame = document.createElement('iframe');
    frame.src = featuredVideo.dataset.embed;
    frame.title = 'Featured sample: webinar and course video edit';
    frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
    frame.allowFullscreen = true;
    holder.appendChild(frame);
    featuredVideo.replaceWith(holder);
  });
}

// ============ Portfolio video gallery ============
// Filter buttons show one type at a time. Clicking a card plays the video in
// a dialog; the YouTube player is only created at that moment. If <dialog>
// is unsupported the card stays a normal link to YouTube.
const workFilters = Array.from(document.querySelectorAll('.work-filter'));
const workItems = Array.from(document.querySelectorAll('.work-item'));
const workDialog = document.getElementById('workDialog');
const workPlayer = document.getElementById('workPlayer');

if (workFilters.length && workItems.length) {
  const filterBar = workFilters[0].parentElement;
  const applyWorkFilter = (filter) => {
    workFilters.forEach((btn) => {
      btn.setAttribute('aria-pressed', String(btn.dataset.filter === filter));
    });
    workItems.forEach((item) => {
      const show =
        filter === 'all' ||
        (filter === 'featured' ? item.hasAttribute('data-featured') : item.dataset.cat === filter);
      item.hidden = !show;
    });
  };
  workFilters.forEach((btn) => {
    btn.addEventListener('click', () => applyWorkFilter(btn.dataset.filter));
  });
  filterBar.hidden = false;
  applyWorkFilter('featured');
}

if (workDialog && workPlayer && typeof workDialog.showModal === 'function') {
  const closeWork = () => {
    workPlayer.innerHTML = '';
    if (workDialog.open) workDialog.close();
  };
  document.querySelectorAll('.work-card[data-video]').forEach((card) => {
    card.addEventListener('click', (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      const frame = document.createElement('iframe');
      frame.src =
        'https://www.youtube-nocookie.com/embed/' +
        encodeURIComponent(card.dataset.video) +
        '?autoplay=1&rel=0';
      frame.title = card.querySelector('.work-title').textContent;
      frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      frame.allowFullscreen = true;
      workPlayer.innerHTML = '';
      workPlayer.appendChild(frame);
      workDialog.classList.toggle('is-vertical', card.hasAttribute('data-vertical'));
      workDialog.showModal();
    });
  });
  document.getElementById('workClose').addEventListener('click', closeWork);
  // A click on the backdrop lands on the dialog element itself.
  workDialog.addEventListener('click', (e) => {
    if (e.target === workDialog) closeWork();
  });
  // Esc closes the dialog natively; make sure the video stops too.
  workDialog.addEventListener('close', () => {
    workPlayer.innerHTML = '';
  });
}

// ============ "Beyond video editing" tabs ============
// WAI-ARIA tabs pattern: roving tabindex so Tab enters/leaves the group once,
// and arrow keys move between tabs inside it.
const beyondTabs = Array.from(document.querySelectorAll('.beyond-tab'));

if (beyondTabs.length) {
  const beyondPanels = beyondTabs.map((tab) =>
    document.getElementById(tab.getAttribute('aria-controls'))
  );

  function selectBeyondTab(index, moveFocus) {
    beyondTabs.forEach((tab, i) => {
      const active = i === index;
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      if (beyondPanels[i]) beyondPanels[i].hidden = !active;
    });
    if (moveFocus) beyondTabs[index].focus();
  }

  beyondTabs.forEach((tab, i) => {
    tab.addEventListener('click', () => selectBeyondTab(i));
    tab.addEventListener('keydown', (e) => {
      const last = beyondTabs.length - 1;
      const moves = {
        ArrowRight: i === last ? 0 : i + 1,
        ArrowLeft: i === 0 ? last : i - 1,
        Home: 0,
        End: last,
      };
      if (moves[e.key] !== undefined) {
        e.preventDefault();
        selectBeyondTab(moves[e.key], true);
      }
    });
  });

  // Collapse to the first panel only now that the tabs are wired up — if this
  // script never ran, all panels stay visible instead of vanishing.
  selectBeyondTab(0);
}

// ============ FAQ accordion ============
document.querySelectorAll('.faq-item').forEach((item) => {
  const question = item.querySelector('.faq-question');
  const answer = item.querySelector('.faq-answer');

  question.addEventListener('click', () => {
    const isOpen = item.classList.contains('open');

    document.querySelectorAll('.faq-item.open').forEach((openItem) => {
      if (openItem !== item) {
        openItem.classList.remove('open');
        openItem.querySelector('.faq-answer').style.maxHeight = null;
        openItem.querySelector('.faq-question').setAttribute('aria-expanded', 'false');
      }
    });

    if (isOpen) {
      item.classList.remove('open');
      answer.style.maxHeight = null;
      question.setAttribute('aria-expanded', 'false');
    } else {
      item.classList.add('open');
      answer.style.maxHeight = `${answer.scrollHeight}px`;
      question.setAttribute('aria-expanded', 'true');
    }
  });
});

// ============ Order form submission ============
// Posts to Web3Forms so submissions land in the inbox reliably. mailto: is kept
// only as a last-resort fallback — on its own it silently fails for anyone
// without a configured desktop mail client (webmail users, many phones), which
// loses the lead with no trace.
const orderForm = document.getElementById('orderForm');
const formNote = document.getElementById('formNote');
const orderSubmit = document.getElementById('orderSubmit');

const ACCESS_KEY_PLACEHOLDER = 'YOUR-WEB3FORMS-ACCESS-KEY';

function buildMailtoFallback() {
  const name = document.getElementById('ofName').value.trim();
  const email = document.getElementById('ofEmail').value.trim();
  const type = document.getElementById('ofServiceType').value;
  const deadline = document.getElementById('ofDeadline').value;
  const clientBudget = document.getElementById('ofClientBudget').value.trim();
  const details = document.getElementById('ofDetails').value.trim();

  const subject = `Video Editing Project Inquiry — ${name}`;
  const bodyLines = [
    `Name: ${name}`,
    `Email: ${email}`,
    `Project type: ${type}`,
    deadline ? `Desired deadline: ${deadline}` : null,
    clientBudget ? `Client budget: ${clientBudget}` : null,
    '',
    'Project details:',
    details,
  ].filter(Boolean);

  return `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(
    bodyLines.join('\n')
  )}`;
}

function setNote(message, state) {
  formNote.textContent = message;
  formNote.className = `form-note${state ? ` form-note-${state}` : ''}`;
}

orderForm.addEventListener('submit', async (e) => {
  e.preventDefault();

  const accessKey = orderForm.querySelector('[name="access_key"]').value;

  // Key not set up yet — don't pretend the message was delivered.
  if (!accessKey || accessKey === ACCESS_KEY_PLACEHOLDER) {
    window.location.href = buildMailtoFallback();
    setNote(
      `Opening your email app. If nothing happens, email me directly at ${CONTACT_EMAIL}.`,
      'warn'
    );
    return;
  }

  orderSubmit.disabled = true;
  setNote('Sending…');

  try {
    const response = await fetch(orderForm.action, {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: new FormData(orderForm),
    });

    if (!response.ok) throw new Error(`Request failed: ${response.status}`);

    orderForm.reset();
    track('submit_order_form');
    setNote("Thanks — your details are in. I'll reply within 24 hours.", 'success');
  } catch (err) {
    // Never strand the visitor: hand them a working path instead.
    setNote(
      `Couldn't send automatically. Opening your email app — or write to ${CONTACT_EMAIL}.`,
      'warn'
    );
    window.location.href = buildMailtoFallback();
  } finally {
    orderSubmit.disabled = false;
  }
});

// ============ Footer year ============
document.getElementById('year').textContent = new Date().getFullYear();
