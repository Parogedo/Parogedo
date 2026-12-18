(() => {
  const body = document.body;
  const header = document.querySelector("[data-header]");
  const menu = document.querySelector("[data-menu]");
  const menuToggle = document.querySelector("[data-menu-toggle]");
  let menuScrollLock = null;

  // Keep the homepage hero video + copy inside short large-screen viewports.
  const hero = document.querySelector(".hero");
  const heroCopy = document.querySelector(".hero__top");
  const heroInner = document.querySelector(".hero__inner");
  if (hero && heroCopy && heroInner) {
    const desktopHero = window.matchMedia("(min-width: 1100px)");
    const fitHeroMedia = () => {
      if (!desktopHero.matches) {
        hero.style.removeProperty("--hero-media-max-h");
        return;
      }
      const styles = getComputedStyle(hero);
      const padTop = parseFloat(styles.paddingTop) || 0;
      const gap = parseFloat(getComputedStyle(heroInner).rowGap || getComputedStyle(heroInner).gap) || 0;
      const copyH = heroCopy.getBoundingClientRect().height;
      const minH = 64;
      const available = window.innerHeight - padTop - gap - copyH;
      hero.style.setProperty("--hero-media-max-h", `${Math.max(minH, available)}px`);
    };
    fitHeroMedia();
    window.addEventListener("resize", fitHeroMedia);
    if (typeof desktopHero.addEventListener === "function") {
      desktopHero.addEventListener("change", fitHeroMedia);
    } else if (typeof desktopHero.addListener === "function") {
      desktopHero.addListener(fitHeroMedia);
    }
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(fitHeroMedia).catch(() => {});
    }
  }

  // Defer the homepage hero reel until near viewport; skip on slow links / reduced motion
  const heroVideo = document.querySelector("[data-hero-video]");
  if (heroVideo) {
    const heroSource = heroVideo.querySelector("source[data-src]");
    const connection = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    const saveData = Boolean(connection?.saveData);
    const slowNet = ["slow-2g", "2g"].includes(connection?.effectiveType || "");
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const skipHeroVideo = reduceMotion || saveData || slowNet;

    const loadHeroVideo = () => {
      if (!heroSource || heroSource.getAttribute("src")) return;
      heroSource.setAttribute("src", heroSource.getAttribute("data-src"));
      heroSource.removeAttribute("data-src");
      heroVideo.setAttribute("autoplay", "");
      heroVideo.load();
      const play = heroVideo.play();
      if (play && typeof play.catch === "function") play.catch(() => {});
    };

    if (skipHeroVideo) {
      heroVideo.removeAttribute("autoplay");
      heroVideo.setAttribute("preload", "none");
    } else if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver(
        (entries, obs) => {
          if (entries.some((entry) => entry.isIntersecting)) {
            loadHeroVideo();
            obs.disconnect();
          }
        },
        { rootMargin: "80px 0px" }
      );
      observer.observe(heroVideo);
    } else {
      loadHeroVideo();
    }
  }

  // Lightweight page skeletons → hold briefly, then swap without layout jump
  if (document.documentElement.classList.contains("has-skeleton")) {
    const reduceSkeletonMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;
    const revealAboveFoldCards = () => {
      const vh = window.innerHeight || document.documentElement.clientHeight || 0;
      document
        .querySelectorAll("[data-page-content] [data-reveal]")
        .forEach((el) => {
          const rect = el.getBoundingClientRect();
          if (rect.top < vh + 48 && rect.bottom > -48) {
            el.classList.add("is-visible");
          }
        });
    };
    const revealPage = () => {
      revealAboveFoldCards();
      window.requestAnimationFrame(() => {
        document.documentElement.classList.add("is-page-ready");
        document.documentElement.classList.remove("has-skeleton");
      });
    };
    if (reduceSkeletonMotion) {
      revealPage();
    } else {
      const started = performance.now();
      const minHoldMs = 0;
      const finish = () => {
        const wait = Math.max(0, minHoldMs - (performance.now() - started));
        window.setTimeout(revealPage, wait);
      };
      if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", finish, { once: true });
      } else {
        finish();
      }
    }
  }

  const isMenuScrollTarget = (target) =>
    Boolean(target && (target === menu || menu?.contains(target)));

  const blockPageScroll = (event) => {
    if (isMenuScrollTarget(event.target)) return;
    event.preventDefault();
  };

  const menuFeatureVideo = menu?.querySelector("[data-menu-feature-video]");
  const menuFeatureMute = menu?.querySelector("[data-menu-feature-mute]");

  const syncMenuFeatureMuteUi = () => {
    if (!menuFeatureVideo || !menuFeatureMute) return;
    const unmuted = !menuFeatureVideo.muted;
    menuFeatureMute.classList.toggle("is-unmuted", unmuted);
    menuFeatureMute.setAttribute("aria-pressed", String(unmuted));
    menuFeatureMute.setAttribute("aria-label", unmuted ? "Mute video" : "Unmute video");
  };

  const ensureMenuFeatureSource = () => {
    if (!menuFeatureVideo) return;
    const source = menuFeatureVideo.querySelector("source[data-src]");
    if (!source || source.getAttribute("src")) return;
    source.setAttribute("src", source.getAttribute("data-src"));
    source.removeAttribute("data-src");
    menuFeatureVideo.load();
  };

  const setMenuFeaturePlayback = (open) => {
    if (!menuFeatureVideo) return;
    if (open) {
      ensureMenuFeatureSource();
      menuFeatureVideo.muted = true;
      syncMenuFeatureMuteUi();
      const playAttempt = menuFeatureVideo.play();
      if (playAttempt?.catch) playAttempt.catch(() => {});
      return;
    }
    menuFeatureVideo.pause();
    menuFeatureVideo.muted = true;
    syncMenuFeatureMuteUi();
  };

  menuFeatureMute?.addEventListener("click", (event) => {
    event.preventDefault();
    event.stopPropagation();
    if (!menuFeatureVideo) return;
    menuFeatureVideo.muted = !menuFeatureVideo.muted;
    if (!menuFeatureVideo.muted) {
      const playAttempt = menuFeatureVideo.play();
      if (playAttempt?.catch) playAttempt.catch(() => {});
    }
    syncMenuFeatureMuteUi();
  });

  const setMenuOpen = (open) => {
    if (!menu || !menuToggle) return;

    const scrollbarGap = open
      ? `${Math.max(0, window.innerWidth - document.documentElement.clientWidth)}px`
      : "";

    document.documentElement.classList.toggle("menu-open", open);
    body.classList.toggle("menu-open", open);
    body.style.paddingRight = scrollbarGap;
    if (header) header.style.paddingRight = scrollbarGap;

    menu.classList.toggle("is-open", open);
    menu.hidden = !open;
    menuToggle.setAttribute("aria-expanded", String(open));
    menuToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");

    if (open) {
      menuScrollLock?.abort();
      menuScrollLock = new AbortController();
      const { signal } = menuScrollLock;
      window.addEventListener("wheel", blockPageScroll, { passive: false, signal });
      window.addEventListener("touchmove", blockPageScroll, { passive: false, signal });
      setMenuFeaturePlayback(true);
    } else {
      menuScrollLock?.abort();
      menuScrollLock = null;
      body.style.paddingRight = "";
      if (header) header.style.paddingRight = "";
      setMenuFeaturePlayback(false);
    }
  };

  menuToggle?.addEventListener("click", () => {
    setMenuOpen(!body.classList.contains("menu-open"));
  });

  menu?.addEventListener("click", (event) => {
    if (event.target === menu) setMenuOpen(false);
  });

  menu?.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setMenuOpen(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") setMenuOpen(false);
  });

  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 24);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Client logo carousel — fades between logo sets
  const clientsRoot = document.querySelector("[data-clients-carousel]");
  if (clientsRoot) {
    const source = clientsRoot.querySelector("[data-clients-source]");
    const stage = clientsRoot.querySelector("[data-clients-stage]");
    const items = source
      ? Array.from(source.querySelectorAll("[data-clients-item]"))
          .map((item) => ({
            name: item.getAttribute("data-name") || "",
            src: (item.getAttribute("data-src") || "").trim(),
          }))
          .filter((item) => item.src)
      : [];
    const reduceClientsMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;
    let slides = [];
    let index = 0;
    let timer = null;
    let perPage = 4;
    let interacting = false;
    let resizeTimer = null;

    const pageSize = () => {
      const width = window.innerWidth;
      if (width <= 640) return 2;
      if (width <= 900) return 3;
      return 4;
    };

    const stop = () => {
      if (timer) {
        window.clearInterval(timer);
        timer = null;
      }
    };

    const show = (nextIndex) => {
      if (!slides.length) return;
      index = ((nextIndex % slides.length) + slides.length) % slides.length;
      slides.forEach((slide, i) => {
        const active = i === index;
        slide.classList.toggle("is-active", active);
        slide.setAttribute("aria-hidden", active ? "false" : "true");
      });
    };

    const start = () => {
      stop();
      if (
        reduceClientsMotion ||
        interacting ||
        document.hidden ||
        slides.length < 2
      ) {
        return;
      }
      timer = window.setInterval(() => show(index + 1), 4200);
    };

    const build = () => {
      if (!stage || !items.length) return;
      const nextPerPage = Math.max(1, Math.min(pageSize(), items.length));
      const sameLayout =
        nextPerPage === perPage &&
        slides.length === Math.ceil(items.length / nextPerPage);
      if (sameLayout && slides.length) return;

      stop();
      perPage = nextPerPage;
      const previousIndex = index;
      stage.replaceChildren();
      slides = [];

      for (let i = 0; i < items.length; i += perPage) {
        const slide = document.createElement("div");
        slide.className = "clients__slide";
        slide.setAttribute("role", "group");
        slide.setAttribute(
          "aria-label",
          `Clients ${i / perPage + 1} of ${Math.ceil(items.length / perPage)}`
        );

        items.slice(i, i + perPage).forEach((item) => {
          const logo = document.createElement("span");
          logo.className = "clients__logo";
          const img = document.createElement("img");
          img.src = item.src;
          img.alt = item.name;
          img.loading = "lazy";
          img.decoding = "async";
          logo.appendChild(img);
          slide.appendChild(logo);
        });

        stage.appendChild(slide);
        slides.push(slide);
      }

      show(Math.min(previousIndex, slides.length - 1));
      start();
    };

    const pause = () => {
      interacting = true;
      stop();
    };

    const resume = () => {
      interacting = false;
      start();
    };

    build();

    clientsRoot.addEventListener("mouseenter", pause);
    clientsRoot.addEventListener("mouseleave", resume);
    clientsRoot.addEventListener("focusin", pause);
    clientsRoot.addEventListener("focusout", (event) => {
      if (!clientsRoot.contains(event.relatedTarget)) resume();
    });
    clientsRoot.addEventListener(
      "pointerdown",
      () => {
        pause();
      },
      { passive: true }
    );
    clientsRoot.addEventListener(
      "pointerup",
      () => {
        window.setTimeout(resume, 1200);
      },
      { passive: true }
    );
    document.addEventListener("visibilitychange", () => {
      if (document.hidden) stop();
      else start();
    });
    window.addEventListener(
      "resize",
      () => {
        window.clearTimeout(resizeTimer);
        resizeTimer = window.setTimeout(build, 120);
      },
      { passive: true }
    );
  }

  // Floating contact: hidden over heroes; lifts then hides over footer
  const floatContact = document.querySelector("[data-float-contact]");
  if (floatContact) {
    const topGuard = document.querySelector(
      ".hero, .service__hero, .work-hero, .contact-hero, .about-hero, .project-detail__hero"
    );
    const footer = document.querySelector(".site-footer");
    let topBlocked = true;
    let footerClearance = 0;
    let footerHidden = false;

    const syncFloatContact = () => {
      const show = !topBlocked && !footerHidden;
      floatContact.classList.toggle("is-visible", show);
      floatContact.classList.toggle("is-footer-hidden", footerHidden);
      floatContact.setAttribute("aria-hidden", show ? "false" : "true");
      floatContact.style.setProperty(
        "--float-clearance",
        show && footerClearance > 0 ? `${Math.ceil(footerClearance)}px` : "0px"
      );
    };

    const updateFooterFloat = () => {
      if (!footer) {
        footerClearance = 0;
        footerHidden = false;
        syncFloatContact();
        return;
      }

      const rect = footer.getBoundingClientRect();
      const vh = window.innerHeight;
      const base = window.matchMedia("(min-width: 640px)").matches ? 24 : 16;
      const gap = 12;
      const footerInView = rect.top < vh && rect.bottom > 0;

      if (!footerInView || rect.top >= vh - 8) {
        footerClearance = 0;
        footerHidden = false;
      } else if (rect.top < vh * 0.5) {
        // Footer owns the lower half — hide floats so they don't cover content
        footerClearance = 0;
        footerHidden = true;
      } else {
        // Footer just entering — lift just above its top edge
        footerClearance = Math.max(0, vh - rect.top - base + gap);
        footerHidden = false;
      }

      syncFloatContact();
    };

    if (topGuard && "IntersectionObserver" in window) {
      const topObserver = new IntersectionObserver(
        ([entry]) => {
          topBlocked = Boolean(entry?.isIntersecting);
          syncFloatContact();
        },
        { threshold: 0, rootMargin: "0px" }
      );
      topObserver.observe(topGuard);
    } else {
      const updateTopBlock = () => {
        topBlocked = window.scrollY < Math.min(280, window.innerHeight * 0.4);
        syncFloatContact();
      };
      window.addEventListener("scroll", updateTopBlock, { passive: true });
      updateTopBlock();
    }

    window.addEventListener("scroll", updateFooterFloat, { passive: true });
    window.addEventListener("resize", updateFooterFloat);
    updateFooterFloat();
    syncFloatContact();
  }

  // Scroll reveal — mark in-view immediately; observe the rest
  const revealEls = [...document.querySelectorAll("[data-reveal]")];
  let revealObserver = null;
  const showReveal = (el) => el.classList.add("is-visible");
  const revealInView = (el) => {
    const rect = el.getBoundingClientRect();
    const vh = window.innerHeight || document.documentElement.clientHeight || 0;
    return rect.top < vh + 40 && rect.bottom > -40;
  };
  const observeReveal = (el) => {
    if (!el || el.classList.contains("is-visible")) return;
    if (revealInView(el)) {
      showReveal(el);
      return;
    }
    if (revealObserver) {
      revealObserver.observe(el);
      return;
    }
    showReveal(el);
  };

  if (revealEls.length) {
    document.documentElement.classList.add("has-reveal");

    const pending = [];
    revealEls.forEach((el) => {
      if (revealInView(el)) showReveal(el);
      else pending.push(el);
    });

    if (pending.length && "IntersectionObserver" in window) {
      revealObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            showReveal(entry.target);
            revealObserver.unobserve(entry.target);
          });
        },
        { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
      );
      pending.forEach((el) => revealObserver.observe(el));
    } else {
      pending.forEach(showReveal);
    }

    // Safety: reveal anything still hidden (including work/journal cards)
    // after skeleton/layout settles — prevents blank grids that look empty.
    window.setTimeout(() => {
      document.querySelectorAll("[data-reveal]").forEach((el) => {
        if (!el.classList.contains("is-visible")) showReveal(el);
      });
    }, 900);
  }

  // Testimonials card carousel — one quote at a time
  const proofRoot = document.querySelector("[data-proof-carousel]");
  if (proofRoot) {
    const slides = Array.from(proofRoot.querySelectorAll("[data-proof-slide]"));
    const prevBtn = proofRoot.querySelector("[data-proof-prev]");
    const nextBtn = proofRoot.querySelector("[data-proof-next]");
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let index = Math.max(
      0,
      slides.findIndex((slide) => slide.classList.contains("is-active"))
    );
    let timer = null;

    const show = (nextIndex) => {
      if (!slides.length) return;
      index = ((nextIndex % slides.length) + slides.length) % slides.length;
      slides.forEach((slide, i) => {
        const active = i === index;
        slide.classList.toggle("is-active", active);
        if (active) slide.removeAttribute("hidden");
        else slide.setAttribute("hidden", "");
      });
    };

    const next = () => show(index + 1);
    const prev = () => show(index - 1);

    const stop = () => {
      if (timer) {
        window.clearInterval(timer);
        timer = null;
      }
    };

    const start = () => {
      stop();
      if (reduceMotion || slides.length < 2) return;
      timer = window.setInterval(next, 10000);
    };

    prevBtn?.addEventListener("click", () => {
      prev();
      start();
    });
    nextBtn?.addEventListener("click", () => {
      next();
      start();
    });

    proofRoot.addEventListener("mouseenter", stop);
    proofRoot.addEventListener("mouseleave", start);
    proofRoot.addEventListener("focusin", stop);
    proofRoot.addEventListener("focusout", (event) => {
      if (!proofRoot.contains(event.relatedTarget)) start();
    });

    show(index);
    start();
  }

  // Studio section: scroll-scrub cards + explore CTA (DGICOLLEKTIVE pattern)
  const studioCards = [...document.querySelectorAll("[data-studio-card]")];
  const studioExplore = document.querySelector("[data-studio-explore]");
  const reduceStudioMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const cardProgress = (card, vh) => {
    const top = card.getBoundingClientRect().top;
    const start = vh * 0.9;
    const end = vh * 0.32;
    const raw = (start - top) / (start - end);
    const progress = Math.min(1, Math.max(0, raw));
    return progress * progress * (3 - 2 * progress);
  };

  if (studioCards.length && !reduceStudioMotion) {
    let studioRaf = 0;

    const scrubStudioCards = () => {
      studioRaf = 0;
      const vh = window.innerHeight || 1;
      const narrow = window.matchMedia("(max-width: 900px)").matches;
      const slide = narrow ? 28 : 70;

      studioCards.forEach((card) => {
        const eased = cardProgress(card, vh);
        card.style.opacity = String(eased);
        const offset = narrow
          ? `${(1 - eased) * Math.min(72, window.innerWidth * 0.18)}px`
          : `${(1 - eased) * slide}%`;
        card.style.transform = `translate3d(${offset}, 0, 0)`;
      });

      if (studioExplore) {
        if (narrow) {
          const last = studioCards[studioCards.length - 1];
          const prev = studioCards[studioCards.length - 2];
          if (last) {
            const lastProgress = cardProgress(last, vh);
            const prevProgress = prev ? cardProgress(prev, vh) : 1;
            const gate = Math.min(1, Math.max(0, (prevProgress - 0.72) / 0.28));
            const eased = lastProgress * gate;
            studioExplore.style.opacity = String(eased);
            studioExplore.style.transform = `translate3d(0, ${(1 - eased) * 2.5}rem, 0)`;
            studioExplore.style.pointerEvents = eased > 0.45 ? "auto" : "none";
          }
        } else if (studioCards[2]) {
          const second = cardProgress(studioCards[1], vh);
          const third = cardProgress(studioCards[2], vh);
          const gate = Math.min(1, Math.max(0, (second - 0.72) / 0.28));
          const eased = third * gate;
          studioExplore.style.opacity = String(eased);
          studioExplore.style.transform = `translate3d(0, ${(1 - eased) * 2.5}rem, 0)`;
          studioExplore.style.pointerEvents = eased > 0.45 ? "auto" : "none";
        } else if (studioCards.length) {
          const last = studioCards[studioCards.length - 1];
          const eased = cardProgress(last, vh);
          studioExplore.style.opacity = String(eased);
          studioExplore.style.transform = `translate3d(0, ${(1 - eased) * 2.5}rem, 0)`;
          studioExplore.style.pointerEvents = eased > 0.45 ? "auto" : "none";
        }
      }
    };

    const requestStudioScrub = () => {
      if (studioRaf) return;
      studioRaf = requestAnimationFrame(scrubStudioCards);
    };

    scrubStudioCards();
    window.addEventListener("scroll", requestStudioScrub, { passive: true });
    window.addEventListener("resize", requestStudioScrub, { passive: true });
  } else {
    studioCards.forEach((card) => {
      card.style.opacity = "1";
      card.style.transform = "none";
    });
    if (studioExplore) {
      studioExplore.style.opacity = "1";
      studioExplore.style.transform = "none";
      studioExplore.style.pointerEvents = "auto";
    }
  }

  const friendlyFetchError =
    "Something went wrong while loading content. Please try again.";

  const setStatus = (root, copySel, message, { error = false } = {}) => {
    const status = root?.querySelector(copySel?.wrap || "[data-status]");
    const copy = root?.querySelector(copySel?.copy || "[data-status-copy]");
    if (!status || !copy) return;
    if (!message) {
      status.hidden = true;
      copy.textContent = "";
      status.classList.remove("is-error");
      return;
    }
    status.hidden = false;
    copy.textContent = message;
    status.classList.toggle("is-error", Boolean(error));
  };

  const fetchJson = async (url) => {
    const response = await fetch(url, {
      headers: { Accept: "application/json" },
    });
    let payload = null;
    try {
      payload = await response.json();
    } catch (_err) {
      payload = null;
    }
    if (!response.ok || !payload?.ok) {
      const apiMessage =
        typeof payload?.error === "string" ? payload.error.trim() : "";
      const looksTechnical =
        !apiMessage ||
        /traceback|exception|integrity|operationalerror|psycopg|sqlalchemy|at 0x/i.test(
          apiMessage
        );
      const message = looksTechnical
        ? response.ok
          ? friendlyFetchError
          : "We could not reach the server. Please try again."
        : apiMessage;
      throw new Error(message);
    }
    return payload;
  };

  // Work index: server filters + paginated load more
  const workBoard = document.querySelector("[data-work-board]");
  if (workBoard) {
    const endpoint = workBoard.getAttribute("data-work-endpoint");
    const workFilters = workBoard.querySelector("[data-work-filters]");
    const workGrid = workBoard.querySelector("[data-work-grid]");
    const workEmpty = workBoard.querySelector("[data-work-empty]");
    const moreWrap = workBoard.querySelector("[data-work-more-wrap]");
    const moreBtn = workBoard.querySelector("[data-work-more]");
    const statusRoot = workBoard;
    const workFilterButtons = workFilters
      ? [...workFilters.querySelectorAll("[data-work-filter]")]
      : [];
    const validWorkFilters = new Set(
      workFilterButtons.map((btn) => btn.getAttribute("data-work-filter")).filter(Boolean)
    );
    let activeCategory =
      workBoard.getAttribute("data-active-category") || "all";
    let nextPage = Number(moreBtn?.getAttribute("data-next-page") || 2);
    let loading = false;

    const syncEmpty = (total, { loading: isLoading = false } = {}) => {
      const count = Number(total);
      const hasContent = count > 0;
      // Never show empty while a request is in flight or after a soft error
      // that left existing cards in the DOM.
      const cardCount = workGrid?.querySelectorAll("[data-work-card]").length || 0;
      const showEmpty = !isLoading && !hasContent && cardCount === 0;
      if (workEmpty) workEmpty.hidden = !showEmpty;
      workGrid?.classList.toggle("is-empty", showEmpty);
      workBoard.setAttribute("data-total-count", String(Number.isFinite(count) ? count : cardCount));
    };

    const revealNewCards = () => {
      workGrid?.querySelectorAll("[data-work-card]").forEach((card) => {
        card.classList.add("is-visible");
        observeReveal?.(card);
      });
    };

    const scrollWorkFilterChip = (button) => {
      if (!button || !workFilters) return;
      const target =
        button.offsetLeft - (workFilters.clientWidth - button.offsetWidth) / 2;
      workFilters.scrollTo({ left: Math.max(0, target), behavior: "smooth" });
    };

    const setActiveFilter = (filter, { scrollChip = true } = {}) => {
      activeCategory = validWorkFilters.has(filter) ? filter : "all";
      workFilterButtons.forEach((button) => {
        const active = button.getAttribute("data-work-filter") === activeCategory;
        button.classList.toggle("is-active", active);
        button.setAttribute("aria-pressed", String(active));
        if (active && scrollChip) scrollWorkFilterChip(button);
      });
      workBoard.setAttribute("data-active-category", activeCategory);
    };

    const workSkeletonTpl = workBoard.querySelector("[data-work-skeleton]");

    const showWorkSkeleton = ({ append = false } = {}) => {
      if (!workGrid || !workSkeletonTpl) return;
      workGrid.classList.add("is-loading");
      workGrid.classList.remove("is-empty");
      workGrid.setAttribute("aria-busy", "true");
      const fragment = document.createDocumentFragment();
      const count = append ? 2 : 4;
      for (let i = 0; i < count; i += 1) {
        fragment.appendChild(workSkeletonTpl.content.cloneNode(true));
      }
      if (append) workGrid.appendChild(fragment);
      else workGrid.replaceChildren(fragment);
      if (workEmpty) workEmpty.hidden = true;
      if (!append && moreWrap) moreWrap.hidden = true;
    };

    const clearWorkSkeleton = () => {
      workGrid?.querySelectorAll(".page-skeleton__work-card").forEach((card) => card.remove());
      workGrid?.classList.remove("is-loading");
      workGrid?.removeAttribute("aria-busy");
    };

    const loadWork = async ({ page = 1, append = false } = {}) => {
      if (!endpoint || loading) return;
      loading = true;
      moreBtn?.setAttribute("aria-busy", "true");
      const previousHtml = !append ? workGrid?.innerHTML || "" : "";
      showWorkSkeleton({ append });
      setStatus(statusRoot, {
        wrap: "[data-work-status]",
        copy: "[data-work-status-copy]",
      }, "");

      try {
        const url = `${endpoint}?category=${encodeURIComponent(activeCategory)}&page=${page}`;
        const payload = await fetchJson(url);
        clearWorkSkeleton();
        if (!append) workGrid.innerHTML = payload.items_html || "";
        else workGrid.insertAdjacentHTML("beforeend", payload.items_html || "");
        syncEmpty(payload.total);
        if (moreWrap && moreBtn) {
          moreWrap.hidden = !payload.has_next;
          nextPage = payload.next_page || page + 1;
          moreBtn.setAttribute("data-next-page", String(nextPage));
        }
        revealNewCards();
      } catch (err) {
        clearWorkSkeleton();
        setStatus(
          statusRoot,
          { wrap: "[data-work-status]", copy: "[data-work-status-copy]" },
          err.message || friendlyFetchError,
          { error: true }
        );
        if (!append && workGrid) {
          workGrid.innerHTML = previousHtml;
          syncEmpty(workGrid.querySelectorAll("[data-work-card]").length);
          revealNewCards();
        }
      } finally {
        loading = false;
        moreBtn?.removeAttribute("aria-busy");
      }
    };

    const applyWorkFilter = (filter, { updateHash = true, scrollChip = true } = {}) => {
      setActiveFilter(filter, { scrollChip });
      if (updateHash) {
        const nextHash = activeCategory === "all" ? "" : `#${activeCategory}`;
        if (nextHash !== window.location.hash) {
          history.replaceState(null, "", `${window.location.pathname}${nextHash}`);
        }
      }
      loadWork({ page: 1, append: false });
    };

    workFilterButtons.forEach((button) => {
      button.addEventListener("click", () => {
        applyWorkFilter(button.getAttribute("data-work-filter") || "all");
      });
    });
    workBoard
      .querySelector("[data-work-empty-reset]")
      ?.addEventListener("click", () => applyWorkFilter("all"));
    moreBtn?.addEventListener("click", () => loadWork({ page: nextPage, append: true }));

    const hashFilter = window.location.hash.replace(/^#/, "");
    if (validWorkFilters.has(hashFilter) && hashFilter !== activeCategory) {
      // Keep the page at the top; hash is only used for filter state.
      applyWorkFilter(hashFilter, { updateHash: false, scrollChip: false });
    } else {
      setActiveFilter(activeCategory, { scrollChip: false });
      syncEmpty(workBoard.getAttribute("data-total-count") || 0);
      revealNewCards();
    }
    if (hashFilter) {
      window.scrollTo(0, 0);
    }

    window.addEventListener("hashchange", () => {
      const next = window.location.hash.replace(/^#/, "");
      applyWorkFilter(validWorkFilters.has(next) ? next : "all", {
        updateHash: false,
        scrollChip: false,
      });
      window.scrollTo(0, 0);
    });
  }

  // Journal index: server filters + paginated load more
  const journalRoot = document.querySelector("[data-journal-filters]");
  if (journalRoot) {
    const endpoint = journalRoot.getAttribute("data-journal-endpoint");
    const filters = [...journalRoot.querySelectorAll("[data-journal-filter]")];
    const journalGrid = journalRoot.querySelector("[data-journal-grid]");
    const empty = journalRoot.querySelector("[data-journal-empty]");
    const moreWrap = journalRoot.querySelector("[data-journal-more-wrap]");
    const moreBtn = journalRoot.querySelector("[data-journal-more]");
    const wideMq = window.matchMedia("(min-width: 1024px)");
    let filterId = journalRoot.getAttribute("data-active-category") || "all";
    let nextPage = Number(moreBtn?.getAttribute("data-next-page") || 2);
    let loading = false;

    const updateCardRhythm = () => {
      const cards = [...journalRoot.querySelectorAll("[data-journal-card]")];
      const wide = wideMq.matches;
      cards.forEach((card, visibleIndex) => {
        card.classList.toggle("journal-card--tall", wide && visibleIndex % 2 === 1);
        card.style.setProperty("--reveal-delay", `${(visibleIndex % 3) * 70}ms`);
        card.classList.add("is-visible");
        observeReveal?.(card);
      });
    };

    const syncEmpty = (total, { loading: isLoading = false } = {}) => {
      const count = Number(total);
      const cardCount = journalGrid?.querySelectorAll("[data-journal-card]").length || 0;
      const showEmpty = !isLoading && !(count > 0) && cardCount === 0;
      if (empty) {
        if (showEmpty) empty.removeAttribute("hidden");
        else empty.setAttribute("hidden", "");
      }
      journalGrid?.classList.toggle("is-empty", showEmpty);
      journalRoot.setAttribute(
        "data-total-count",
        String(Number.isFinite(count) ? count : cardCount)
      );
    };

    const journalFiltersEl = journalRoot.querySelector("[data-journal-filter]")?.parentElement;

    const scrollJournalFilterChip = (button) => {
      if (!button || !journalFiltersEl) return;
      const target =
        button.offsetLeft - (journalFiltersEl.clientWidth - button.offsetWidth) / 2;
      journalFiltersEl.scrollTo({ left: Math.max(0, target), behavior: "smooth" });
    };

    const setActiveFilter = (id, { scrollChip = true } = {}) => {
      filterId = id || "all";
      filters.forEach((btn) => {
        const active = btn.getAttribute("data-journal-filter") === filterId;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-selected", active ? "true" : "false");
        if (active && scrollChip) scrollJournalFilterChip(btn);
      });
      journalRoot.setAttribute("data-active-category", filterId);
    };

    const skeletonTpl = journalRoot.querySelector("[data-journal-skeleton]");

    const showJournalSkeleton = ({ append = false } = {}) => {
      if (!journalGrid || !skeletonTpl) return;
      journalGrid.classList.add("is-loading");
      journalGrid.classList.remove("is-empty");
      journalGrid.setAttribute("aria-busy", "true");
      const fragment = document.createDocumentFragment();
      const count = append ? 3 : 6;
      for (let i = 0; i < count; i += 1) {
        fragment.appendChild(skeletonTpl.content.cloneNode(true));
      }
      if (append) journalGrid.appendChild(fragment);
      else journalGrid.replaceChildren(fragment);
      if (empty) empty.setAttribute("hidden", "");
      if (!append && moreWrap) moreWrap.hidden = true;
    };

    const clearJournalSkeleton = () => {
      journalGrid?.querySelectorAll(".page-skeleton__journal-card").forEach((card) => card.remove());
      journalGrid?.classList.remove("is-loading");
      journalGrid?.removeAttribute("aria-busy");
    };

    const loadJournal = async ({ page = 1, append = false } = {}) => {
      if (!endpoint || loading) return;
      loading = true;
      moreBtn?.setAttribute("aria-busy", "true");
      const previousHtml = !append ? journalGrid?.innerHTML || "" : "";
      showJournalSkeleton({ append });
      setStatus(
        journalRoot,
        { wrap: "[data-journal-status]", copy: "[data-journal-status-copy]" },
        ""
      );
      try {
        const url = `${endpoint}?category=${encodeURIComponent(filterId)}&page=${page}`;
        const payload = await fetchJson(url);
        clearJournalSkeleton();
        if (!append) journalGrid.innerHTML = payload.items_html || "";
        else journalGrid.insertAdjacentHTML("beforeend", payload.items_html || "");
        syncEmpty(payload.total);
        if (moreWrap && moreBtn) {
          moreWrap.hidden = !payload.has_next;
          nextPage = payload.next_page || page + 1;
          moreBtn.setAttribute("data-next-page", String(nextPage));
        }
        setStatus(
          journalRoot,
          { wrap: "[data-journal-status]", copy: "[data-journal-status-copy]" },
          ""
        );
        updateCardRhythm();
      } catch (err) {
        clearJournalSkeleton();
        setStatus(
          journalRoot,
          { wrap: "[data-journal-status]", copy: "[data-journal-status-copy]" },
          err.message || friendlyFetchError,
          { error: true }
        );
        if (!append) {
          if (journalGrid) journalGrid.innerHTML = "";
          syncEmpty(0);
        }
      } finally {
        loading = false;
        moreBtn?.removeAttribute("aria-busy");
      }
    };

    const applyFilter = (id) => {
      setActiveFilter(id);
      loadJournal({ page: 1, append: false });
    };

    filters.forEach((btn) => {
      btn.addEventListener("click", () =>
        applyFilter(btn.getAttribute("data-journal-filter") || "all")
      );
    });
    journalRoot
      .querySelector("[data-journal-empty-reset]")
      ?.addEventListener("click", () => applyFilter("all"));
    moreBtn?.addEventListener("click", () => loadJournal({ page: nextPage, append: true }));

    if (typeof wideMq.addEventListener === "function") {
      wideMq.addEventListener("change", updateCardRhythm);
    } else if (typeof wideMq.addListener === "function") {
      wideMq.addListener(updateCardRhythm);
    }

    setActiveFilter(filterId, { scrollChip: false });
    syncEmpty(journalRoot.getAttribute("data-total-count") || 0);
    updateCardRhythm();
  }

  // FAQ load more (site + venture)
  document.querySelectorAll("[data-faq-list]").forEach((faqRoot) => {
    const endpoint = faqRoot.getAttribute("data-faq-endpoint");
    const scope = faqRoot.getAttribute("data-faq-scope") || "site";
    const list = faqRoot.querySelector("[data-faq-items]");
    const moreWrap = faqRoot.querySelector("[data-faq-more-wrap]");
    const moreBtn = faqRoot.querySelector("[data-faq-more]");
    if (!endpoint || !list || !moreBtn) return;
    let nextPage = Number(moreBtn.getAttribute("data-next-page") || 2);
    let loading = false;

    moreBtn.addEventListener("click", async () => {
      if (loading) return;
      loading = true;
      moreBtn.setAttribute("aria-busy", "true");
      setStatus(
        faqRoot,
        { wrap: "[data-faq-status]", copy: "[data-faq-status-copy]" },
        "Loading more questions…"
      );
      try {
        const url = `${endpoint}?scope=${encodeURIComponent(scope)}&page=${nextPage}`;
        const payload = await fetchJson(url);
        list.insertAdjacentHTML("beforeend", payload.items_html || "");
        if (moreWrap) moreWrap.hidden = !payload.has_next;
        nextPage = payload.next_page || nextPage + 1;
        moreBtn.setAttribute("data-next-page", String(nextPage));
        setStatus(
          faqRoot,
          { wrap: "[data-faq-status]", copy: "[data-faq-status-copy]" },
          ""
        );
        // Re-bind new details via existing FAQ animation loop if needed
        document.dispatchEvent(new CustomEvent("faq:updated"));
      } catch (err) {
        setStatus(
          faqRoot,
          { wrap: "[data-faq-status]", copy: "[data-faq-status-copy]" },
          err.message || friendlyFetchError,
          { error: true }
        );
      } finally {
        loading = false;
        moreBtn.removeAttribute("aria-busy");
      }
    });
  });

  // FAQ accordion height animation
  const faqItems = [...document.querySelectorAll(".faq__item")];
  if (faqItems.length) {
    const reduceFaqMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    const panelOf = (item) => item.querySelector(".faq__answer");

    const closeFaq = (item) => {
      const panel = panelOf(item);
      if (!panel || !item.open) return;

      if (reduceFaqMotion) {
        item.open = false;
        panel.style.height = "0px";
        panel.style.opacity = "0";
        return;
      }

      panel.style.height = `${panel.scrollHeight}px`;
      panel.style.opacity = "1";
      void panel.offsetHeight;
      panel.style.height = "0px";
      panel.style.opacity = "0";

      const onEnd = (event) => {
        if (event.propertyName !== "height") return;
        item.open = false;
        panel.removeEventListener("transitionend", onEnd);
      };
      panel.addEventListener("transitionend", onEnd);
    };

    const openFaq = (item) => {
      const panel = panelOf(item);
      if (!panel) return;

      faqItems.forEach((other) => {
        if (other !== item) closeFaq(other);
      });

      item.open = true;

      if (reduceFaqMotion) {
        panel.style.height = "auto";
        panel.style.opacity = "1";
        return;
      }

      panel.style.height = "0px";
      panel.style.opacity = "0";
      void panel.offsetHeight;
      panel.style.height = `${panel.scrollHeight}px`;
      panel.style.opacity = "1";

      const onEnd = (event) => {
        if (event.propertyName !== "height") return;
        if (item.open) panel.style.height = "auto";
        panel.removeEventListener("transitionend", onEnd);
      };
      panel.addEventListener("transitionend", onEnd);
    };

    faqItems.forEach((item, index) => {
      const summary = item.querySelector("summary");
      const panel = panelOf(item);
      if (!summary || !panel) return;

      if (index === 0) {
        item.open = true;
        panel.style.height = "auto";
        panel.style.opacity = "1";
      } else {
        item.open = false;
        panel.style.height = "0px";
        panel.style.opacity = "0";
      }

      summary.addEventListener("click", (event) => {
        event.preventDefault();
        if (item.open) closeFaq(item);
        else openFaq(item);
      });
    });
  }

  // Contact intake toggle + service pills
  const intake = document.querySelector("[data-intake]");
  if (intake) {
    const tabs = intake.querySelectorAll("[data-intake-tab]");
    const panels = intake.querySelectorAll("[data-intake-panel]");

    const showMode = (mode) => {
      tabs.forEach((tab) => {
        const active = tab.getAttribute("data-intake-tab") === mode;
        tab.classList.toggle("is-active", active);
        tab.setAttribute("aria-selected", active ? "true" : "false");
      });
      panels.forEach((panel) => {
        const active = panel.getAttribute("data-intake-panel") === mode;
        panel.classList.toggle("hidden", !active);
        panel.classList.toggle("is-hidden", !active);
        if (active) panel.removeAttribute("hidden");
        else panel.setAttribute("hidden", "");
      });
    };

    tabs.forEach((tab) => {
      tab.addEventListener("click", () => showMode(tab.getAttribute("data-intake-tab")));
    });

    const syncPills = () => {
      intake.querySelectorAll("[data-service-pills] .service-pill").forEach((pill) => {
        const input = pill.querySelector('input[type="checkbox"]');
        pill.classList.toggle("is-active", Boolean(input?.checked));
      });
    };

    intake.querySelectorAll("[data-service-pills] input[type='checkbox']").forEach((input) => {
      input.addEventListener("change", syncPills);
    });
    syncPills();
  }

  // Custom select menus (all form <select> elements)
  const CHEVRON_SVG =
    '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true">' +
    '<path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.5" ' +
    'stroke-linecap="round" stroke-linejoin="round"/></svg>';

    const closeAllCustomSelects = (except) => {
    document.querySelectorAll(".custom-select.is-open").forEach((wrap) => {
      if (except && wrap === except) return;
      wrap.classList.remove("is-open");
      const trigger = wrap.querySelector(".custom-select__trigger");
      const menu = wrap.querySelector(".custom-select__menu");
      trigger?.setAttribute("aria-expanded", "false");
      if (menu) {
        menu.hidden = true;
        menu.setAttribute("aria-hidden", "true");
      }
    });
  };

  const enhanceSelect = (select) => {
    if (!(select instanceof HTMLSelectElement)) return;
    if (select.dataset.customSelect === "on") return;
    if (select.multiple) return;

    select.dataset.customSelect = "on";
    select.classList.add("custom-select__native");
    select.setAttribute("tabindex", "-1");
    select.setAttribute("aria-hidden", "true");

    const wrap = document.createElement("div");
    wrap.className = "custom-select";
    if (select.disabled) wrap.classList.add("is-disabled");
    select.parentNode.insertBefore(wrap, select);
    wrap.appendChild(select);

    const trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "custom-select__trigger";
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");
    if (select.id) trigger.id = `${select.id}-trigger`;
    if (select.disabled) trigger.disabled = true;

    const valueEl = document.createElement("span");
    valueEl.className = "custom-select__value";

    const chevron = document.createElement("span");
    chevron.className = "custom-select__chevron";
    chevron.setAttribute("aria-hidden", "true");
    chevron.innerHTML = CHEVRON_SVG;

    trigger.append(valueEl, chevron);

    const menu = document.createElement("ul");
    menu.className = "custom-select__menu";
    menu.setAttribute("role", "listbox");
    menu.hidden = true;
    menu.setAttribute("aria-hidden", "true");
    menu.id = select.id
      ? `${select.id}-listbox`
      : `custom-select-${Math.random().toString(36).slice(2, 9)}`;
    trigger.setAttribute("aria-controls", menu.id);

    wrap.append(trigger, menu);

    let activeIndex = -1;

    const optionButtons = () =>
      Array.from(menu.querySelectorAll(".custom-select__option"));

    const syncLabel = () => {
      const selected = select.options[select.selectedIndex];
      const text = selected?.textContent?.trim() || "";
      const isPlaceholder = !selected || selected.value === "";
      valueEl.textContent = text || "Select";
      valueEl.classList.toggle("is-placeholder", isPlaceholder);
      trigger.setAttribute("aria-label", select.getAttribute("aria-label") || text || "Select option");
    };

    const syncSelectedUi = () => {
      optionButtons().forEach((btn) => {
        const selected = btn.dataset.value === select.value;
        btn.classList.toggle("is-selected", selected);
        btn.setAttribute("aria-selected", selected ? "true" : "false");
      });
      syncLabel();
    };

    const buildOptions = () => {
      menu.replaceChildren();
      Array.from(select.options).forEach((opt, index) => {
        const li = document.createElement("li");
        li.setAttribute("role", "presentation");

        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "custom-select__option";
        btn.setAttribute("role", "option");
        btn.dataset.value = opt.value;
        btn.dataset.index = String(index);
        btn.textContent = opt.textContent?.trim() || "";
        if (opt.value === "") btn.classList.add("is-placeholder");
        if (opt.disabled) {
          btn.disabled = true;
          btn.classList.add("is-disabled");
        }

        btn.addEventListener("click", (event) => {
          event.preventDefault();
          if (opt.disabled) return;
          select.value = opt.value;
          select.dispatchEvent(new Event("change", { bubbles: true }));
          syncSelectedUi();
          closeMenu();
          trigger.focus();
        });

        li.appendChild(btn);
        menu.appendChild(li);
      });
      syncSelectedUi();
    };

    const setActive = (index) => {
      const buttons = optionButtons().filter((btn) => !btn.disabled);
      if (!buttons.length) return;
      const clamped = ((index % buttons.length) + buttons.length) % buttons.length;
      activeIndex = clamped;
      optionButtons().forEach((btn) => btn.classList.remove("is-active"));
      const active = buttons[clamped];
      active.classList.add("is-active");
      active.scrollIntoView({ block: "nearest" });
    };

    const openMenu = () => {
      if (select.disabled) return;
      closeAllCustomSelects(wrap);
      menu.hidden = false;
      menu.setAttribute("aria-hidden", "false");
      wrap.classList.add("is-open");
      trigger.setAttribute("aria-expanded", "true");
      const selectedBtn = optionButtons().find((btn) => btn.classList.contains("is-selected"));
      const enabled = optionButtons().filter((btn) => !btn.disabled);
      const start = selectedBtn ? enabled.indexOf(selectedBtn) : 0;
      setActive(start >= 0 ? start : 0);
    };

    const closeMenu = () => {
      wrap.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
      menu.hidden = true;
      menu.setAttribute("aria-hidden", "true");
      optionButtons().forEach((btn) => btn.classList.remove("is-active"));
      activeIndex = -1;
    };

    const toggleMenu = () => {
      if (wrap.classList.contains("is-open")) closeMenu();
      else openMenu();
    };

    trigger.addEventListener("click", (event) => {
      event.preventDefault();
      toggleMenu();
    });

    trigger.addEventListener("keydown", (event) => {
      const open = wrap.classList.contains("is-open");
      if (event.key === "ArrowDown" || event.key === "ArrowUp") {
        event.preventDefault();
        if (!open) {
          openMenu();
          return;
        }
        setActive(activeIndex + (event.key === "ArrowDown" ? 1 : -1));
        return;
      }
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        if (!open) {
          openMenu();
          return;
        }
        const enabled = optionButtons().filter((btn) => !btn.disabled);
        const active = enabled[activeIndex];
        active?.click();
        return;
      }
      if (event.key === "Escape" && open) {
        event.preventDefault();
        closeMenu();
        return;
      }
      if (event.key === "Tab" && open) closeMenu();
    });

    select.addEventListener("change", syncSelectedUi);

    // Rebuild if options change (rare, but keeps form re-renders safe)
    const observer = new MutationObserver(buildOptions);
    observer.observe(select, { childList: true, subtree: true, attributes: true });

    buildOptions();
  };

  document.querySelectorAll("select").forEach(enhanceSelect);

  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    if (target.closest(".custom-select")) return;
    closeAllCustomSelects();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeAllCustomSelects();
  });
})();

  const toastHost = document.querySelector("[data-toast-host]");
  const TOAST_MS = 8000;
  const dismissToast = (toast) => {
    toast?.remove();
  };
  const armToast = (toast) => {
    if (!toast) return;
    let hideTimer = 0;
    const scheduleHide = (delay) => {
      window.clearTimeout(hideTimer);
      hideTimer = window.setTimeout(() => dismissToast(toast), delay);
    };
    toast.querySelector("[data-toast-close]")?.addEventListener("click", () => {
      window.clearTimeout(hideTimer);
      dismissToast(toast);
    });
    toast.addEventListener("mouseenter", () => window.clearTimeout(hideTimer));
    toast.addEventListener("mouseleave", () => scheduleHide(2400));
    toast.addEventListener("focusin", () => window.clearTimeout(hideTimer));
    toast.addEventListener("focusout", () => scheduleHide(2400));
    scheduleHide(TOAST_MS);
  };
  const showToast = (message, { error = false } = {}) => {
    if (!toastHost || !message) return;
    toastHost.querySelectorAll(".site-toast").forEach((toast) => dismissToast(toast));
    const toast = document.createElement("div");
    toast.className = `site-toast ${error ? "site-toast--error" : "site-toast--success"}`;
    toast.setAttribute("role", "status");
    toast.innerHTML = `<p class="site-toast__copy"></p><button type="button" class="site-toast__close" data-toast-close aria-label="Dismiss message">×</button>`;
    toast.querySelector(".site-toast__copy").textContent = message;
    toastHost.appendChild(toast);
    armToast(toast);
  };
  toastHost?.querySelectorAll(".site-toast").forEach(armToast);

  const clearAjaxErrors = (form) => {
    form.querySelectorAll("[data-ajax-error]").forEach((node) => node.remove());
  };

  const showAjaxErrors = (form, errors) => {
    clearAjaxErrors(form);
    if (!errors) return;
    Object.entries(errors).forEach(([name, message]) => {
      if (!message || name === "__all__") return;
      const field = form.querySelector(`[name="${CSS.escape(name)}"]`);
      if (!field) return;
      const note = document.createElement("span");
      note.className = "contact-field-error";
      note.dataset.ajaxError = "true";
      note.textContent = message;
      (field.closest("label, fieldset") || field.parentElement)?.appendChild(note);
    });
  };

  document.querySelectorAll("[data-ajax-form], [data-cta-form]").forEach((form) => {
    const submit = form.querySelector("[data-ajax-submit], [data-cta-submit]");
    const defaultLabel = submit?.getAttribute("data-default-label") || submit?.textContent || "Submit";
    const successLabel = submit?.getAttribute("data-success-label") || "Message sent";
    let sending = false;
    let sentTimer = 0;

    const setSubmitState = (state) => {
      if (!submit) return;
      submit.classList.toggle("is-sent", state === "sent");
      submit.disabled = state === "sending" || state === "sent";
      if (state === "sending") submit.textContent = "Sending…";
      else if (state === "sent") submit.textContent = successLabel;
      else submit.textContent = defaultLabel;
    };

    const resetSentState = () => {
      window.clearTimeout(sentTimer);
      if (submit?.classList.contains("is-sent")) setSubmitState("idle");
    };
    form.addEventListener("input", resetSentState);
    form.addEventListener("change", resetSentState);

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (sending) return;
      if (!form.reportValidity()) return;
      sending = true;
      clearAjaxErrors(form);
      setSubmitState("sending");
      try {
        const response = await fetch(form.getAttribute("action") || window.location.href, {
          method: "POST",
          body: new FormData(form),
          headers: {
            Accept: "application/json",
            "X-Requested-With": "XMLHttpRequest",
          },
        });
        let payload = null;
        try {
          payload = await response.json();
        } catch (_err) {
          payload = null;
        }
        if (!response.ok || !payload?.ok) {
          showAjaxErrors(form, payload?.errors);
          throw new Error(payload?.error || "We could not send your message just now. Please try again.");
        }
        form.reset();
        setSubmitState("sent");
        showToast(payload.message || "Message received. We review all briefs within 24 business hours.");
        window.clearTimeout(sentTimer);
        sentTimer = window.setTimeout(() => {
          if (submit?.classList.contains("is-sent")) setSubmitState("idle");
        }, 1000);
      } catch (err) {
        setSubmitState("idle");
        showToast(err.message || "We could not send your message just now. Please try again.", {
          error: true,
        });
      } finally {
        sending = false;
      }
    });
  });
