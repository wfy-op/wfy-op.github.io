---
layout: archive
title: "Daily Paper"
permalink: /daily-paper/
author_profile: false
sitemap: false
---

{% include base_path %}

<p class="page-intro">Curated daily paper picks. Click any title to open the source article or expand the abstract inline.</p>

{% assign sorted_entries = site.data.daily_papers | sort: "date" | reverse %}

{% for entry in sorted_entries %}
<section class="paper-date-section">
  <h2>{{ entry.date }}</h2>
  {% if entry.comment %}
    <p class="paper-date-comment">{{ entry.comment }}</p>
  {% endif %}

  {% for paper in entry.papers %}
  <article class="paper-card">
    {% if paper.title %}
      <p class="paper-title">
        <a href="{{ paper.link }}" target="_blank" rel="noopener noreferrer">{{ paper.title }}</a>
        {% if paper.link contains 'arxiv.org' %}
          <a href="{{ paper.link }}" class="paper-link-badge badge-arxiv" target="_blank" rel="noopener">arXiv</a>
        {% elsif paper.link contains 'link.aps.org' or paper.link contains 'journals.aps.org' %}
          <a href="{{ paper.link }}" class="paper-link-badge badge-aps" target="_blank" rel="noopener">APS</a>
        {% elsif paper.link contains 'nature.com' %}
          <a href="{{ paper.link }}" class="paper-link-badge badge-nature" target="_blank" rel="noopener">Nature</a>
        {% elsif paper.link contains 'iopscience.iop.org' or paper.link contains 'iopp.org' %}
          <a href="{{ paper.link }}" class="paper-link-badge badge-iop" target="_blank" rel="noopener">IOP</a>
        {% elsif paper.link contains 'doi.org' %}
          <a href="{{ paper.link }}" class="paper-link-badge badge-doi" target="_blank" rel="noopener">DOI</a>
        {% endif %}
      </p>
      {% if paper.authors and paper.authors != "" %}
        <p class="paper-authors" data-authors="{{ paper.authors | escape }}"><span class="authors-text">{{ paper.authors }}</span></p>
      {% endif %}
      {% if paper.affiliations and paper.affiliations != "" %}
        <p class="paper-affiliations">{{ paper.affiliations }}</p>
      {% endif %}
      {% if paper.abstract and paper.abstract != "" %}
        <button type="button" class="paper-abstract-toggle" onclick="this.nextElementSibling.classList.toggle('show'); this.textContent = this.nextElementSibling.classList.contains('show') ? 'Hide abstract' : 'Show abstract';">Show abstract</button>
        <div class="paper-abstract">{{ paper.abstract }}</div>
      {% endif %}
      {% if paper.comment %}
        <p class="paper-comment">{{ paper.comment }}</p>
      {% endif %}
    {% else %}
      <p class="paper-title">
        <a href="{{ paper.link }}" target="_blank" rel="noopener noreferrer">{{ paper.link }}</a>
        <span class="paper-pending">Metadata pending (run fetch_papers.py)</span>
      </p>
    {% endif %}
  </article>
  {% endfor %}
</section>
{% endfor %}

{% if site.data.daily_papers.size == 0 %}
  <p class="no-papers-msg">暂无论文分享，敬请期待！</p>
{% endif %}

<script>
(function () {
  var THRESHOLD = 10;
  document.querySelectorAll('.paper-authors').forEach(function (el) {
    var raw = el.getAttribute('data-authors') || '';
    var parts = raw.split(',').map(function (s) { return s.trim(); }).filter(Boolean);
    if (parts.length <= THRESHOLD) return;

    var visible = parts.slice(0, THRESHOLD);
    var hidden  = parts.slice(THRESHOLD);

    var span = el.querySelector('.authors-text');
    span.innerHTML =
      visible.join(', ') +
      ', <span class="authors-extra">' + hidden.join(', ') + '</span>' +
      ' <button type="button" class="authors-toggle" aria-expanded="false">+' + hidden.length + ' more</button>';

    el.classList.add('paper-authors-collapsed');

    span.querySelector('.authors-toggle').addEventListener('click', function () {
      var extraEl  = span.querySelector('.authors-extra');
      var expanded = extraEl.classList.toggle('show');
      this.textContent = expanded ? '− less' : '+' + hidden.length + ' more';
      this.setAttribute('aria-expanded', expanded);
    });
  });
})();
</script>
