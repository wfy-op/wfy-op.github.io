---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: false
---

{% if author.googlescholar %}
  You can also find my articles on <u><a href="{{author.googlescholar}}">my Google Scholar profile</a>.</u>
{% endif %}

{% include base_path %}

<p class="page-intro">Two journal articles, one conference paper accepted to SIGKDD 2027, one arXiv preprint, and one accepted patent application across photonics and memristor-based computing. All PCSEL optimization outputs report numerical simulation results.</p>

<div class="doc-split" markdown="1">
<aside class="doc-rail" markdown="0">
  <p class="doc-rail__label">Categories</p>
  <nav class="doc-rail-nav" aria-label="Publication categories">
    <a href="#pub-conference">Conference Papers <span>1</span></a>
    <a href="#pub-preprints">Preprints <span>1</span></a>
    <a href="#pub-journals">Journal Articles <span>2</span></a>
    <a href="#pub-patent">Patent &amp; Monograph <span>2</span></a>
  </nav>
</aside>

<div class="doc-stream" markdown="1">
<section id="pub-conference" class="research-section research-section--bib research-section--first" markdown="1">
## Conference Papers

<div class="publication-card-grid" markdown="0">
  <article class="publication-card">
    <span class="publication-card__venue">SIGKDD 2027<small>Accepted · Co-first</small></span>
    <div class="publication-card__main">
      <h3>When Every Simulation Counts: Value-Based Reinforcement Learning for Accelerated Photonics Inverse Design</h3>
      <p class="publication-card__authors">Longying Wen*, <strong>Feiyang Wu*</strong>, Jinglin Yu*, Chongxian Yuan, Renjie Li, and Zhaoyu Zhang</p>
      <p class="publication-card__summary">A matched study of seven value-based RL configurations for PCSEL inverse design under the same 83-call FDTD budget. Co-first author (Longying Wen, Feiyang Wu, and Jinglin Yu contributed equally).</p>
      <figure class="publication-card__figure">
        <img src="{{ '/images/research/preprints/value_rl_matched_comparison.png' | relative_url }}" alt="Matched comparison table for seven value-based reinforcement-learning configurations under an 83-call FDTD budget" loading="lazy" width="1545" height="570">
        <figcaption>Matched multi-metric comparison from Table 1. Dueling DQN leads the endpoint, efficiency, cross-seed robustness, and mean-Q columns under the shared budget.</figcaption>
      </figure>
      <details class="publication-detail">
        <summary>Result and evidence boundary</summary>
        <div class="publication-detail__body">
          <p><strong>Result:</strong> Dueling DQN was the only tested variant to improve all four seeds. Relative to the first evaluated designs, its selected structures increased mean Q from 2.18 &times; 10<sup>5</sup> to 5.63 &times; 10<sup>6</sup>, reduced wavelength error by 64%, and increased upward power by 47%.</p>
          <p><strong>Evidence boundary:</strong> The results shown here are from the arXiv version and numerical FDTD experiments; the optimized PCSELs have not yet been fabricated or optically characterized.</p>
        </div>
      </details>
      <div class="publication-card__actions">
        <a class="btn" href="https://arxiv.org/abs/2607.23469">arXiv</a>
        <a class="btn" href="https://arxiv.org/pdf/2607.23469">PDF</a>
        <a class="btn" href="https://github.com/Longying-Wen/PCSEL-RL">Code</a>
      </div>
    </div>
  </article>
</div>
</section>

<section id="pub-preprints" class="research-section research-section--bib" markdown="1">
## Preprints

<div class="publication-card-grid" markdown="0">
  <article class="publication-card publication-card--preprint">
    <span class="publication-card__venue">arXiv:2607.21772<small>July 2026 · Co-first</small></span>
    <div class="publication-card__main">
      <h3>Reliability-Aware Bayesian Optimization of 1310 nm PCSELs with FDTD Verification</h3>
      <p class="publication-card__authors">Jinglin Yu*, <strong>Feiyang Wu*</strong>, Longying Wen*, Chongxian Yuan, Renjie Li, and Zhaoyu Zhang</p>
      <p class="publication-card__summary">Reliability-aware Bayesian optimization coupling wavelength placement, beam quality, and Q-fit reliability to screen FDTD candidates. Co-first author (Jinglin Yu, Feiyang Wu, and Longying Wen contributed equally).</p>
      <figure class="publication-card__figure">
        <img src="{{ '/images/research/preprints/bo_reliability_workflow.png' | relative_url }}" alt="Reliability-aware PCSEL candidate-selection workflow linking scripted offsets to resonance, Q-fit reliability, and far-field divergence" loading="lazy" width="1611" height="420">
        <figcaption>Physical map from Fig. 2. Candidate selection couples resonance placement, Q-fit reliability, and far-field width instead of maximizing raw Q alone.</figcaption>
      </figure>
      <details class="publication-detail">
        <summary>Result and evidence boundary</summary>
        <div class="publication-detail__body">
          <p><strong>Result:</strong> Three 80-evaluation runs each produced 5-15 joint-filter candidates. Fresh-model reconstructions retained Q<sub>eff</sub> = 4.33 &times; 10<sup>6</sup> to 7.76 &times; 10<sup>6</sup> at 1308.23-1310.90 nm with approximately 0.84&deg; divergence.</p>
          <p><strong>Evidence boundary:</strong> arXiv v1 preprint reporting reconstructed full-wave simulations; the results are a verified numerical candidate pool, not measured laser performance.</p>
        </div>
      </details>
      <div class="publication-card__actions">
        <a class="btn" href="https://arxiv.org/abs/2607.21772">arXiv</a>
        <a class="btn" href="https://arxiv.org/pdf/2607.21772">PDF</a>
      </div>
    </div>
  </article>
</div>
</section>

<section id="pub-journals" class="research-section research-section--bib" markdown="1">
## Journal Articles

<div class="publication-card-grid" markdown="0">
  <article class="publication-card">
    <span class="publication-card__venue">Advanced Materials<small>2025 · 37(17), 2412006</small></span>
    <div class="publication-card__main">
      <h3>An Adaptive Solid-State Synapse with Bi-Directional Relaxation for Multimodal Recognition and Spatio-Temporal Learning</h3>
      <p class="publication-card__authors">F. Nie, H. Fang, J. Wang, L. Zhao, C. Jia, S. Ma, <strong>F. Wu</strong>, et al.</p>
      <p class="publication-card__note"><strong>Contribution:</strong> Text/speech preprocessing, MATLAB training workflow, code debugging, and result visualization for multimodal reservoir-computing tasks.</p>
      <div class="publication-card__actions">
        <a class="btn" href="https://doi.org/10.1002/adma.202412006">DOI</a>
      </div>
    </div>
  </article>

  <article class="publication-card">
    <span class="publication-card__venue">Materials Futures<small>2023 · 2(3), 035302</small></span>
    <div class="publication-card__main">
      <h3>Ultrathin SrTiO3-based oxide memristor with both drift and diffusive dynamics as versatile synaptic emulators for neuromorphic computing</h3>
      <p class="publication-card__authors">F. Nie, J. Wang, H. Fang, S. Ma, <strong>F. Wu</strong>, et al.</p>
      <p class="publication-card__note"><strong>Contribution:</strong> Data processing, MATLAB readout-training support, debugging, and result visualization for memristor-based learning tasks.</p>
      <div class="publication-card__actions">
        <a class="btn" href="https://doi.org/10.1088/2752-5724/ace3dc">DOI</a>
      </div>
    </div>
  </article>
</div>
</section>

<section id="pub-patent" class="research-section research-section--bib" markdown="1">
## Patent &amp; Technical Monograph

<div class="publication-card-grid" markdown="0">
  <article class="publication-card">
    <span class="publication-card__venue">CNIPA Patent App.<small>2026 · Accepted</small></span>
    <div class="publication-card__main">
      <h3>Semiconductor Laser Automated Design Optimization Method and Storage Medium <span class="publication-card__zh" lang="zh">半导体激光器自动化设计优化方法及存储介质</span></h3>
      <p class="publication-card__authors">Zhaoyu Zhang, <strong>Feiyang Wu</strong>, Sixuan Mao, and Kebo He · The Chinese University of Hong Kong, Shenzhen</p>
      <p class="publication-card__note">Application no. <strong>CN 202610820592.4</strong> (2026-06-08). Accepted application; not a granted patent.</p>
    </div>
  </article>

  <article class="publication-card">
    <span class="publication-card__venue">Technical Monograph<small>Ongoing</small></span>
    <div class="publication-card__main">
      <h3>PCSELBook: PCSEL Theory, Simulation, and Device Physics</h3>
      <p class="publication-card__summary">A living technical monograph connecting PCSEL electromagnetic theory, numerical methods, epitaxy, quantum-well gain, coupled device physics, and practical validation cases.</p>
      <div class="publication-card__actions">
        <a class="btn" href="https://pcsel-knowledge-site.pages.dev/">Knowledge site</a>
        <a class="btn" href="https://github.com/wfy-op/PCSELbook">GitHub</a>
        <a class="btn" href="{{ '/posts/2026/04/pcselbook/' | relative_url }}">Project note</a>
      </div>
    </div>
  </article>
</div>

<p class="home-section-link"><a href="{{ '/projects/' | relative_url }}">Browse research software and public artifacts</a></p>
</section>
</div>
</div>
