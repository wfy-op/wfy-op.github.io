/* Progressive site enhancements: sticky-rail scroll spy, note topic filter, subtle back-to-top. */
(function () {
  'use strict';

  /* 1. Sticky rail scroll spy across Home, PCSEL, Projects, Publications, and CV */
  var navContainers = document.querySelectorAll('.rail-nav, .section-index, .doc-rail-nav');
  if (navContainers.length > 0 && 'IntersectionObserver' in window) {
    Array.prototype.slice.call(navContainers).forEach(function (nav) {
      var navLinks = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
      var sections = navLinks
        .map(function (link) {
          var id = link.getAttribute('href').slice(1);
          return { link: link, target: document.getElementById(id) };
        })
        .filter(function (item) {
          return Boolean(item.target);
        });

      if (sections.length === 0) return;

      var setActive = function (activeId) {
        sections.forEach(function (item) {
          var isMatch = item.target.id === activeId;
          item.link.classList.toggle('is-active', isMatch);
          if (isMatch) {
            item.link.setAttribute('aria-current', 'location');
          } else {
            item.link.removeAttribute('aria-current');
          }
        });
      };

      setActive(sections[0].target.id);

      navLinks.forEach(function (link) {
        link.addEventListener('click', function () {
          setActive(link.getAttribute('href').slice(1));
        });
      });

      var observer = new IntersectionObserver(
        function (entries) {
          if (window.scrollY < 40) {
            setActive(sections[0].target.id);
            return;
          }
          var visible = entries
            .filter(function (entry) { return entry.isIntersecting; })
            .sort(function (a, b) { return a.boundingClientRect.top - b.boundingClientRect.top; });
          if (visible.length > 0) {
            setActive(visible[0].target.id);
          }
        },
        { rootMargin: '-84px 0px -65% 0px', threshold: 0 }
      );

      sections.forEach(function (item) {
        observer.observe(item.target);
      });

      window.addEventListener('scroll', function () {
        if (window.scrollY < 40) {
          setActive(sections[0].target.id);
        }
      }, { passive: true });
    });
  }

  /* 2. Category filter on Notes page */
  var filterBar = document.querySelector('.note-filter-bar');
  if (filterBar) {
    var buttons = Array.prototype.slice.call(filterBar.querySelectorAll('[data-note-filter]'));
    var cards = Array.prototype.slice.call(document.querySelectorAll('.zhihu-note-card[data-note-cat]'));

    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.getAttribute('data-note-filter');
        buttons.forEach(function (other) {
          var active = other === btn;
          other.classList.toggle('is-active', active);
          other.setAttribute('aria-pressed', active ? 'true' : 'false');
        });
        cards.forEach(function (card) {
          var show = cat === 'all' || card.getAttribute('data-note-cat') === cat;
          card.classList.toggle('is-hidden', !show);
        });
      });
    });
  }

  /* 3. Subtle back-to-top button for tall pages */
  if (document.documentElement.scrollHeight > window.innerHeight * 1.6) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'back-to-top';
    btn.setAttribute('aria-label', 'Back to top');
    btn.innerHTML = '&uarr;';
    btn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
    document.body.appendChild(btn);

    var toggle = function () {
      btn.classList.toggle('is-visible', window.scrollY > 560);
    };
    window.addEventListener('scroll', toggle, { passive: true });
    toggle();
  }
})();
