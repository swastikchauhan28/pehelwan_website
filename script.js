document.documentElement.classList.add('js');

// Keep the fixed navigation readable as the page changes from film to content.
const siteHeader = document.querySelector('.site-header');
if (siteHeader) {
  const syncHeader = () => siteHeader.classList.toggle('is-scrolled', window.scrollY > 32);
  syncHeader();
  window.addEventListener('scroll', syncHeader, { passive: true });
}

const menuToggle = document.querySelector('.menu-toggle');
const primaryNav = document.querySelector('.primary-nav');

if (menuToggle && primaryNav) {
  const closeMenu = () => {
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Open menu');
    primaryNav.classList.remove('is-open');
  };

  menuToggle.addEventListener('click', () => {
    const isOpen = menuToggle.getAttribute('aria-expanded') === 'true';
    menuToggle.setAttribute('aria-expanded', String(!isOpen));
    menuToggle.setAttribute('aria-label', isOpen ? 'Open menu' : 'Close menu');
    primaryNav.classList.toggle('is-open', !isOpen);
  });

  primaryNav.addEventListener('click', (event) => {
    if (event.target.closest('a')) closeMenu();
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuToggle.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menuToggle.focus();
    }
  });

  window.matchMedia('(min-width: 1151px)').addEventListener('change', (event) => {
    if (event.matches) closeMenu();
  });
}

// Viewport motion enhances the narrative; elements stay visible until they enter view.
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

// Ease coarse desktop wheel steps without taking over touch, trackpads or keyboard input.
const desktopWheel = window.matchMedia('(min-width: 901px)');
let wheelFrame = 0;
let wheelPosition = 0;
let wheelDestination = 0;
let wheelLastTime = 0;

const stopWheelSmoothing = () => {
  if (wheelFrame) cancelAnimationFrame(wheelFrame);
  wheelFrame = 0;
  wheelLastTime = 0;
  document.documentElement.classList.remove('wheel-smoothing');
};

const advanceWheel = (time) => {
  // Another input changed the scroll position; let that input take control.
  if (Math.abs(window.scrollY - wheelPosition) > 3) {
    stopWheelSmoothing();
    return;
  }

  const elapsed = wheelLastTime ? Math.min(time - wheelLastTime, 50) : 16;
  wheelLastTime = time;
  wheelDestination = Math.min(wheelDestination, Math.max(0, document.documentElement.scrollHeight - window.innerHeight));
  wheelPosition += (wheelDestination - wheelPosition) * (1 - Math.exp(-elapsed / 195));

  if (Math.abs(wheelDestination - wheelPosition) < 0.5) {
    window.scrollTo(0, wheelDestination);
    stopWheelSmoothing();
    return;
  }

  window.scrollTo(0, wheelPosition);
  wheelFrame = requestAnimationFrame(advanceWheel);
};

const scrollableAncestorCanMove = (target, direction) => {
  let node = target;
  while (node && node !== document.body) {
    if (node.nodeType === 1) {
      const overflow = window.getComputedStyle(node).overflowY;
      const limit = node.scrollHeight - node.clientHeight;
      if (/(auto|scroll)/.test(overflow) && limit > 1 &&
          (direction > 0 ? node.scrollTop < limit - 1 : node.scrollTop > 1)) return true;
    }
    node = node.parentElement;
  }
  return false;
};

window.addEventListener('wheel', (event) => {
  if (!desktopWheel.matches || reducedMotion.matches || event.defaultPrevented ||
      event.ctrlKey || event.metaKey || event.shiftKey || Math.abs(event.deltaX) > Math.abs(event.deltaY) ||
      (event.deltaMode === 0 && Math.abs(event.deltaY) < 40) ||
      event.target?.closest?.('input, textarea, select, [contenteditable], [data-native-scroll]')) {
    stopWheelSmoothing();
    return;
  }

  const rawDelta = event.deltaY * (event.deltaMode === 1 ? 18 : event.deltaMode === 2 ? window.innerHeight : 1);
  if (!rawDelta || scrollableAncestorCanMove(event.target, rawDelta)) {
    stopWheelSmoothing();
    return;
  }

  const maxScroll = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
  const startingTarget = wheelFrame ? wheelDestination : window.scrollY;
  const delta = Math.max(-320, Math.min(320, rawDelta * 1.05));
  const nextTarget = Math.max(0, Math.min(maxScroll, startingTarget + delta));
  if (Math.abs(nextTarget - startingTarget) < 0.5) {
    if (wheelFrame) event.preventDefault();
    return;
  }

  event.preventDefault();
  if (!wheelFrame) {
    wheelPosition = window.scrollY;
    wheelLastTime = 0;
    // Each animation frame must set an exact position, not trigger CSS smooth scrolling.
    document.documentElement.classList.add('wheel-smoothing');
  }
  wheelDestination = nextTarget;
  if (!wheelFrame) wheelFrame = requestAnimationFrame(advanceWheel);
}, { passive: false });

document.addEventListener('click', stopWheelSmoothing);
window.addEventListener('touchstart', stopWheelSmoothing, { passive: true });
window.addEventListener('keydown', (event) => {
  if (['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' ', 'Spacebar'].includes(event.key)) stopWheelSmoothing();
});
window.addEventListener('resize', stopWheelSmoothing);
window.addEventListener('pagehide', stopWheelSmoothing);
desktopWheel.addEventListener?.('change', stopWheelSmoothing);
reducedMotion.addEventListener?.('change', stopWheelSmoothing);

if ('IntersectionObserver' in window && !reducedMotion.matches) {
  const revealTargets = document.querySelectorAll(
    '.domain-film-context, .demo-copy, .story-evidence > a, .chapter-transition, .mission-bridge-inner, .section-heading, .system-architecture, .fleet-heading, .fleet-film, .depth-simulation-heading, .depth-simulation-media, .technology-story, .mission-planning, .application-card, .work-card, .engineering-image, .video-shell, .status-grid > *'
  );

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('in-view');
      revealObserver.unobserve(entry.target);
    });
  }, { threshold: 0.08, rootMargin: '0px 0px -5% 0px' });

  revealTargets.forEach((target) => {
    if (target.matches('.application-card, .work-card')) {
      const siblings = Array.from(target.parentElement.children);
      target.style.setProperty('--motion-delay', `${siblings.indexOf(target) * 90}ms`);
    }
    revealObserver.observe(target);
  });

  reducedMotion.addEventListener?.('change', (event) => {
    if (event.matches) revealObserver.disconnect();
  });
}

// The three local SVG scenes stay static without JS. Unlike one-time reveals,
// this visibility state pauses their loops offscreen, in hidden tabs and on reduced motion.
const fieldGraphics = Array.from(document.querySelectorAll('.field-graphic'));
if ('IntersectionObserver' in window && fieldGraphics.length) {
  const fieldVisibility = new Map(fieldGraphics.map((graphic) => [graphic, false]));
  const syncFieldMotion = () => {
    fieldVisibility.forEach((visible, graphic) => {
      graphic.classList.toggle('is-illustration-visible', visible && !document.hidden && !reducedMotion.matches);
    });
  };
  const fieldObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => fieldVisibility.set(entry.target, entry.isIntersecting));
    syncFieldMotion();
  }, { threshold: 0 });
  fieldGraphics.forEach((graphic) => fieldObserver.observe(graphic));
  document.addEventListener('visibilitychange', syncFieldMotion);
  reducedMotion.addEventListener?.('change', syncFieldMotion);
}

// Each story follows page position in both directions, with no nested scroll area.
document.querySelectorAll('[data-feature-story]').forEach((story) => {
  const stage = story.querySelector('[data-feature-stage]');
  const steps = Array.from(story.querySelectorAll('[data-feature-step]'));
  const grid = story.closest('[data-feature-grid]');
  const previous = story.querySelector('[data-feature-previous]');
  const next = story.querySelector('[data-feature-next]');
  const position = story.querySelector('[data-feature-position]');
  const media = grid?.querySelector('.system-architecture');
  const engineeringImage = grid?.querySelector('.engineering-image');
  const property = story.classList.contains('engineering-story') ? 'engineering' : 'feature';
  if (!stage || !steps.length || !grid || !previous || !next || !position) return;
  let active = -1;
  let distance = 1;
  let pinTop = 0;
  let frame = 0;

  const selectFeature = (index) => {
    if (index === active) return;
    active = index;
    steps.forEach((step, stepIndex) => {
      const selected = stepIndex === index;
      step.classList.toggle('is-active-feature', selected);
      step.setAttribute('aria-hidden', String(!selected));
    });
    previous.disabled = index === 0;
    next.disabled = index === steps.length - 1;
    const label = steps[index].dataset.featureLabel || steps[index].querySelector('span').textContent;
    position.textContent = `${label} · ${index + 1} / ${steps.length}`;
  };
  const syncFeature = () => {
    frame = 0;
    if (!story.classList.contains('is-feature-story')) return;
    const progress = (pinTop - story.getBoundingClientRect().top) / distance;
    selectFeature(Math.max(0, Math.min(steps.length - 1, Math.floor(progress))));
  };
  const scheduleFeature = () => {
    if (!frame) frame = requestAnimationFrame(syncFeature);
  };
  const restoreFeatureList = () => {
    story.classList.remove('is-feature-story');
    grid.classList.remove('has-feature-story');
    story.style.removeProperty(`--${property}-track-height`);
    story.style.removeProperty(`--${property}-pin-top`);
    grid.style.removeProperty('--feature-media-pin-top');
    grid.style.removeProperty('--engineering-image-pin-top');
    steps.forEach((step) => {
      step.classList.remove('is-active-feature');
      step.removeAttribute('aria-hidden');
    });
    active = -1;
  };
  const layoutFeatures = () => {
    if (reducedMotion.matches) return restoreFeatureList();
    story.classList.add('is-feature-story');
    grid.classList.add('has-feature-story');
    if (active < 0) selectFeature(0);
    const headerHeight = siteHeader?.getBoundingClientRect().height || 0;
    const available = window.innerHeight - headerHeight - 32;
    const stageHeight = Math.ceil(stage.getBoundingClientRect().height);
    // A short or highly zoomed viewport must never trap or clip a description.
    if (stageHeight > available) return restoreFeatureList();
    pinTop = headerHeight + 16 + (available - stageHeight) / 2;
    distance = Math.max(220, Math.min(360, window.innerHeight * 0.4));
    story.style.setProperty(`--${property}-pin-top`, `${pinTop}px`);
    story.style.setProperty(`--${property}-track-height`, `${stageHeight + distance * steps.length}px`);
    if (media) {
      const mediaHeight = media.getBoundingClientRect().height;
      grid.style.setProperty('--feature-media-pin-top', `${headerHeight + 16 + Math.max(0, (available - mediaHeight) / 2)}px`);
    }
    if (engineeringImage) {
      const imageHeight = engineeringImage.getBoundingClientRect().height;
      grid.style.setProperty('--engineering-image-pin-top', `${headerHeight + 16 + Math.max(0, (available - imageHeight) / 2)}px`);
    }
    syncFeature();
  };
  const goToFeature = (index) => {
    if (index < 0 || index >= steps.length) return;
    const start = window.scrollY + story.getBoundingClientRect().top - pinTop;
    window.scrollTo({ top: start + distance * (index + 0.08), behavior: 'smooth' });
  };
  previous.addEventListener('click', () => goToFeature(active - 1));
  next.addEventListener('click', () => goToFeature(active + 1));
  window.addEventListener('scroll', scheduleFeature, { passive: true });
  window.addEventListener('resize', layoutFeatures);
  window.addEventListener('pageshow', layoutFeatures);
  reducedMotion.addEventListener?.('change', layoutFeatures);
  document.fonts?.ready.then(layoutFeatures);
  layoutFeatures();
});

// The silent hero film is decorative; the poster remains when playback is unavailable.
const heroVideo = document.querySelector('.hero-background-video');
if (heroVideo) {
  let heroVisible = false;
  const syncHeroVideo = () => {
    if (heroVisible && !reducedMotion.matches && !document.hidden) {
      const attempt = heroVideo.play();
      attempt?.catch(() => {});
    } else {
      heroVideo.pause();
    }
  };
  if ('IntersectionObserver' in window) {
    const heroObserver = new IntersectionObserver(([entry]) => {
      heroVisible = entry.isIntersecting;
      syncHeroVideo();
    }, { threshold: 0.05 });
    heroObserver.observe(document.querySelector('.hero'));
  } else {
    heroVisible = true;
    syncHeroVideo();
  }
  reducedMotion.addEventListener?.('change', syncHeroVideo);
  document.addEventListener('visibilitychange', syncHeroVideo);
}

// Chapters follow the page in both directions, including the long software chapter.
const storyChapters = Array.from(document.querySelectorAll('[data-story-chapter]'));
const chapterLinks = Array.from(document.querySelectorAll('[data-chapter-link]'));
const pageProgress = document.querySelector('.page-story-progress > span');
const mobileChapter = document.querySelector('.chapter-mobile-label');
if (storyChapters.length && pageProgress) {
  let chapterFrame = 0;
  let activeChapter = '';
  const syncChapters = () => {
    chapterFrame = 0;
    const headerHeight = siteHeader?.getBoundingClientRect().height || 0;
    const readingLine = headerHeight + Math.min(180, window.innerHeight * 0.2);
    let current = storyChapters[0].dataset.storyChapter;
    storyChapters.forEach((chapter) => {
      if (chapter.getBoundingClientRect().top <= readingLine) current = chapter.dataset.storyChapter;
    });
    if (current !== activeChapter) {
      chapterLinks.forEach((link) => {
        if (link.dataset.chapterLink === current) {
          link.setAttribute('aria-current', 'step');
          if (mobileChapter) mobileChapter.textContent = link.textContent.trim();
        } else link.removeAttribute('aria-current');
      });
      activeChapter = current;
    }
    const distance = document.documentElement.scrollHeight - window.innerHeight;
    const progress = distance > 0 ? Math.max(0, Math.min(1, window.scrollY / distance)) : 0;
    pageProgress.style.transform = `scaleX(${progress})`;
  };
  const scheduleChapters = () => {
    if (!chapterFrame) chapterFrame = requestAnimationFrame(syncChapters);
  };
  window.addEventListener('scroll', scheduleChapters, { passive: true });
  window.addEventListener('resize', scheduleChapters);
  window.addEventListener('pageshow', scheduleChapters);
  scheduleChapters();
}

// Muted showcase clips start in view and pause offscreen to avoid loading every film at once.
const autoVideos = document.querySelectorAll('.auto-video');

if (autoVideos.length && 'IntersectionObserver' in window) {
  const playbackState = new WeakMap();

  const playAutomatically = (video) => {
    const state = playbackState.get(video);
    state.autoRequest = true;
    const attempt = video.play();
    attempt?.catch?.(() => {
      state.autoRequest = false;
    });
  };

  const pauseForVisibility = (video) => {
    if (video.paused) return;
    const state = playbackState.get(video);
    // A manually started clip needs another user action after leaving view.
    if (!state.autoPlaying && !state.autoRequest) state.userPaused = true;
    state.visibilityPause = true;
    video.pause();
  };

  const mediaObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      const video = entry.target;
      const state = playbackState.get(video);
      state.visible = entry.isIntersecting && entry.intersectionRatio >= 0.3;
      if (!state.visible) {
        pauseForVisibility(video);
      } else if (!reducedMotion.matches && !state.userPaused && !state.autoRequest && video.paused) {
        playAutomatically(video);
      }
    });
  }, { threshold: 0.3 });

  autoVideos.forEach((video) => {
    const state = { visible: false, autoRequest: false, autoPlaying: false, userPaused: false, visibilityPause: false };
    playbackState.set(video, state);

    video.addEventListener('play', () => {
      const fromAuto = state.autoRequest;
      state.autoRequest = false;
      if (fromAuto) {
        state.autoPlaying = true;
      } else {
        state.userPaused = false;
        state.autoPlaying = false;
      }
      // A delayed play request must not start after the clip leaves view.
      if (fromAuto && (!state.visible || reducedMotion.matches)) pauseForVisibility(video);
    });

    video.addEventListener('pause', () => {
      if (state.visibilityPause) {
        state.visibilityPause = false;
      } else {
        state.userPaused = true;
      }
      state.autoPlaying = false;
    });

    mediaObserver.observe(video);
  });

  reducedMotion.addEventListener?.('change', (event) => {
    autoVideos.forEach((video) => {
      const state = playbackState.get(video);
      if (event.matches && state.autoPlaying) pauseForVisibility(video);
      if (!event.matches && state.visible && !state.userPaused && !state.autoRequest && video.paused) {
        playAutomatically(video);
      }
    });
  });
}

// Keep the registration response on this page; the approved service delivers the message.
const interestForm = document.querySelector('#interest-form');
if (interestForm) {
  const submitButton = interestForm.querySelector('button[type="submit"]');
  const feedback = interestForm.querySelector('#interest-feedback');
  let sending = false;
  submitButton.disabled = false;

  interestForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (sending) return;
    sending = true;
    submitButton.disabled = true;
    submitButton.textContent = 'Sending…';
    feedback.textContent = '';
    feedback.dataset.state = '';

    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch(interestForm.action, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(interestForm))),
        signal: controller.signal,
      });
      const result = await response.json();
      if (!response.ok || (result?.success !== true && result?.success !== 'true')) {
        const activationRequired = typeof result?.message === 'string' && /activat/i.test(result.message);
        feedback.dataset.state = activationRequired ? 'activation' : 'error';
        feedback.textContent = activationRequired
          ? 'This form is waiting for our inbox to be activated. Please call us below for now.'
          : 'We could not send this right now. Please try again or call us below.';
        return;
      }
      interestForm.reset();
      feedback.dataset.state = 'success';
      feedback.textContent = 'Thanks. Your interest has been submitted.';
    } catch {
      feedback.dataset.state = 'error';
      feedback.textContent = 'We could not send this right now. Please try again or call us below.';
    } finally {
      window.clearTimeout(timeout);
      sending = false;
      submitButton.disabled = false;
      submitButton.textContent = 'Register interest';
    }
  });
}
