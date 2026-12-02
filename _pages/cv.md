---
layout: archive
title: "Curriculum Vitae"
permalink: /cv/
author_profile: false
redirect_from:
  - /resume
---

<p class="page-intro">Education, research experience, publications, software, and academic background in semiconductor photonics and computational modeling.</p>

<div class="doc-split" markdown="1">
<aside class="doc-rail" markdown="0">
  <div class="cv-downloads" aria-label="Download curriculum vitae">
    <p class="doc-rail__label">Download PDF</p>
    <div class="cv-downloads__actions">
      <a class="btn btn--primary" href="{{ '/files/Feiyang-Wu-CV-EN.pdf' | relative_url }}" download>English CV</a>
      <a class="btn" href="{{ '/files/Feiyang-Wu-CV-ZH.pdf' | relative_url }}" download lang="zh">中文简历</a>
    </div>
    <span class="content-updated">Updated Nov 2026 · 2 pages each</span>
  </div>

  <p class="doc-rail__label">Sections</p>
  <nav class="doc-rail-nav" aria-label="CV sections">
    <a href="#cv-education">Position &amp; Education</a>
    <a href="#cv-experience">Research Experience</a>
    <a href="#cv-publications">Publications &amp; Patent</a>
    <a href="#cv-software">Software &amp; Resources</a>
    <a href="#cv-awards">Honors &amp; Awards</a>
    <a href="#cv-skills">Skills &amp; Community</a>
  </nav>
</aside>

<div class="doc-stream" markdown="1">
<section id="cv-education" class="cv-section cv-section--first" markdown="1">
## Position &amp; Education

<div class="cv-timeline" markdown="0">
  <article class="cv-entry">
    <div class="cv-entry__period">Sep 2026 – Present</div>
    <div class="cv-entry__body">
      <h3>Ph.D. Student · Semiconductor Photonics</h3>
      <p class="cv-entry__org">School of Science and Engineering, The Chinese University of Hong Kong, Shenzhen</p>
      <p>Supervised by Prof. Zhaoyu Zhang. Research on GaAs PCSEL device modeling, numerical verification, and automated inverse-design workflows.</p>
    </div>
  </article>

  <article class="cv-entry">
    <div class="cv-entry__period">Sep 2021 – Jun 2025</div>
    <div class="cv-entry__body">
      <h3>B.Sc. in Physics (Honors)</h3>
      <p class="cv-entry__org">Taishan College, Shandong University</p>
      <p>Taishan College honors physics track · GPA: 82.9 / 100.</p>
    </div>
  </article>
</div>
</section>

<section id="cv-experience" class="cv-section" markdown="1">
## Research Experience

<div class="cv-timeline" markdown="0">
  <article class="cv-entry">
    <div class="cv-entry__period">Aug 2025 – Present</div>
    <div class="cv-entry__body">
      <h3>PCSEL Modeling, Inverse Design, and Characterization</h3>
      <p class="cv-entry__org">CUHK-Shenzhen · Joined as Research Assistant (Aug 2025), Ph.D. Student (Sep 2026)</p>
      <ul>
        <li>Modeled <strong>band-edge modes in 940 and 980 nm GaAs PCSELs</strong> using Python and Java APIs in COMSOL and Lumerical FDTD to scan lattice period, hole shape, etch depth, and epitaxy at the &Gamma; point; identified substrate/buffer field leakage in misleading high-<em>Q</em> modes. <a href="{{ '/research/pcsel/' | relative_url }}#selected-validation">Mode profiles &amp; convergence checks</a></li>
        <li>Developed a Python <strong>finite-array coupled-wave solver</strong> resolving lateral edge flux and vertical upward/downward radiation, validated via mesh/Fourier-cutoff convergence and field-overlap mode matching.</li>
        <li>Modeled <strong>current spreading in larger apertures</strong> across the ITO layer, junction, and substrate return path to compare continuous versus segmented p-contacts for injection uniformity and Joule heating.</li>
        <li>Co-first author on two <strong>1310 nm inverse-design studies</strong>: a SIGKDD 2027 accepted paper comparing seven DQN variants across four matched seeds under an 83-call FDTD budget (Dueling DQN achieved 25.8&times; mean simulated <em>Q</em>), and a Bayesian optimization preprint screening candidates by wavelength, beam divergence, and <em>Q</em>-fit reliability. <a href="{{ '/publications/' | relative_url }}">Papers &amp; simulation results</a></li>
        <li>Built a <strong>photoluminescence setup</strong> and contributed to optical/electrical pumping measurements (L-I-V, spectra, beam profiles), KLayout mask design, ICP etch tuning, and SEM-informed optical mode modeling.</li>
      </ul>
    </div>
  </article>

  <article class="cv-entry">
    <div class="cv-entry__period">Jan 2024 – Jun 2025</div>
    <div class="cv-entry__body">
      <h3>LN/LT Waveguide Mode Analysis and Phase Matching</h3>
      <p class="cv-entry__org">Shandong University · Advised by Prof. Lei Wang</p>
      <p>Built COMSOL models for thin-film lithium niobate and lithium tantalate ridge waveguides; analyzed geometry-dependent effective indices and quasi-phase-matching wavelengths.</p>
    </div>
  </article>

  <article class="cv-entry">
    <div class="cv-entry__period">Oct 2022 – Oct 2023</div>
    <div class="cv-entry__body">
      <h3>Memristor-Based Reservoir Computing</h3>
      <p class="cv-entry__org">Shandong University · Advised by Prof. Limei Zheng</p>
      <p>Processed text and speech datasets, implemented MATLAB training workflows, and debugged multimodal recognition and spatio-temporal learning pipelines.</p>
    </div>
  </article>

  <article class="cv-entry">
    <div class="cv-entry__period">Summer 2022</div>
    <div class="cv-entry__body">
      <h3>Black-Hole Accretion Simulation</h3>
      <p class="cv-entry__org">Shanghai Astronomical Observatory, CAS · Advised by Prof. Feng Yuan</p>
      <p>Used the ZEUS hydrodynamics code to study gas accretion flows.</p>
    </div>
  </article>
</div>
</section>

<section id="cv-publications" class="cv-section" markdown="1">
## Publications &amp; Patent

<div class="cv-pub-list" markdown="0">
  <article class="cv-pub-item">
    <span class="cv-pub-item__tag">Conference · 2027</span>
    <p>L. Wen*, <strong>F. Wu*</strong>, J. Yu*, C. Yuan, R. Li, and Z. Zhang. <em>When Every Simulation Counts: Value-Based Reinforcement Learning for Accelerated Photonics Inverse Design</em>. <strong>SIGKDD 2027 (Accepted)</strong>. Co-first author. <a href="https://arxiv.org/abs/2607.23469">arXiv:2607.23469</a></p>
  </article>

  <article class="cv-pub-item">
    <span class="cv-pub-item__tag">Preprint · 2026</span>
    <p>J. Yu*, <strong>F. Wu*</strong>, L. Wen*, C. Yuan, R. Li, and Z. Zhang. <em>Reliability-Aware Bayesian Optimization of 1310 nm PCSELs with FDTD Verification</em>. arXiv:2607.21772, 2026. Co-first author. <a href="https://arxiv.org/abs/2607.21772">arXiv</a></p>
  </article>

  <article class="cv-pub-item">
    <span class="cv-pub-item__tag">Journal · 2025</span>
    <p>F. Nie, H. Fang, J. Wang, L. Zhao, C. Jia, S. Ma, <strong>F. Wu</strong>, et al. <em>An Adaptive Solid-State Synapse with Bi-Directional Relaxation for Multimodal Recognition and Spatio-Temporal Learning</em>. Advanced Materials, 2025, 37(17): 2412006. <a href="https://doi.org/10.1002/adma.202412006">DOI</a></p>
  </article>

  <article class="cv-pub-item">
    <span class="cv-pub-item__tag">Journal · 2023</span>
    <p>F. Nie, J. Wang, H. Fang, S. Ma, <strong>F. Wu</strong>, et al. <em>Ultrathin SrTiO<sub>3</sub>-based oxide memristor with both drift and diffusive dynamics as versatile synaptic emulators for neuromorphic computing</em>. Materials Futures, 2023, 2(3): 035302. <a href="https://doi.org/10.1088/2752-5724/ace3dc">DOI</a></p>
  </article>

  <article class="cv-pub-item">
    <span class="cv-pub-item__tag">Patent App. · 2026</span>
    <p>Z. Zhang, <strong>F. Wu</strong>, S. Mao, and K. He. <em>Semiconductor Laser Automated Design Optimization Method and Storage Medium</em> (<span lang="zh">半导体激光器自动化设计优化方法及存储介质</span>). CN 202610820592.4, accepted by CNIPA on 2026-06-08. Applicant: CUHK-Shenzhen. Status: accepted application, not a granted patent.</p>
  </article>
</div>
</section>

<section id="cv-software" class="cv-section" markdown="1">
## Selected Software &amp; Learning Resources

<div class="cv-compact-grid" markdown="0">
  <article>
    <h3>PCSEL computational tools</h3>
    <p>CWT solvers, COMSOL–CWT batch workflows, and research-agent orchestration with recorded model assumptions and validation status.</p>
  </article>
  <article>
    <h3>NOEL experimental data system</h3>
    <p>Internal Node.js/Python/SQLite workspace for process, experiment, and test records, incremental imports, batch comparisons, and traceable reports.</p>
  </article>
  <article>
    <h3>Public learning resources</h3>
    <p><a href="https://pcsel-knowledge-site.pages.dev/">PCSELBook knowledge site</a> (evolving monograph and numerical examples) and <a href="https://optical-lab-feiyang.pages.dev/">Optical Lab</a> (interactive geometric and paraxial optics workbench).</p>
  </article>
</div>

<p class="home-section-link"><a href="{{ '/projects/' | relative_url }}">Browse all projects and tools</a></p>
</section>

<section id="cv-awards" class="cv-section" markdown="1">
## Honors &amp; Awards

<dl class="cv-award-list" markdown="0">
  <div><dt>2024.10</dt><dd><strong>University Third Prize</strong>, Shandong University Academic Award</dd></div>
  <div><dt>2023.10</dt><dd><strong>University First Prize</strong>, Shandong University Special Award (Research &amp; Innovation)</dd></div>
  <div><dt>2023.07</dt><dd><strong>National Second Prize</strong>, China Undergraduate Physics Experiment Competition</dd></div>
  <div><dt>2022.10</dt><dd><strong>National Second Prize</strong>, China Undergraduate Physics Academic Competition (CUPT)</dd></div>
  <div><dt>2022.07</dt><dd><strong>Regional Second Prize</strong>, CUPT East China Region</dd></div>
</dl>
</section>

<section id="cv-skills" class="cv-section" markdown="1">
## Skills, Community &amp; Languages

<dl class="cv-spec-grid" markdown="0">
  <div>
    <dt>Modeling</dt>
    <dd>COMSOL, Lumerical FDTD; CWT, FDTD, FEM, PWEM, RCWA; mode analysis, parameter sweeps, and convergence checks.</dd>
  </div>
  <div>
    <dt>Programming</dt>
    <dd>Python, MATLAB, Java APIs; scientific data workflows, solver automation, LaTeX, and Mathematica.</dd>
  </div>
  <div>
    <dt>Laboratory</dt>
    <dd>Photoluminescence, optical/electrical pumping, L-I-V and spectral/beam characterization; ICP, KLayout, and SEM analysis.</dd>
  </div>
  <div>
    <dt>Community &amp; Languages</dt>
    <dd>Physics notes on <a href="https://www.zhihu.com/people/fei-yu-33-8">Zhihu</a>, contributor to the <a href="https://space.bilibili.com/1601830564">Taishan Seminar</a>, co-founder of the Physics Innovation and Competition Alliance (SDU). Chinese (native); English: IELTS 6.5 (L 6.0 / R 6.5 / W 6.0 / S 6.5).</dd>
  </div>
</dl>
</section>
</div>
</div>
