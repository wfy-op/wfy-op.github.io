---
layout: archive
title: "CV"
permalink: /cv/
author_profile: false
redirect_from:
  - /resume
---

<p class="page-intro">My education, research experience, publications, and selected projects.</p>

<div class="cv-downloads" aria-label="Download curriculum vitae">
  <a class="btn btn--primary" href="{{ '/files/Feiyang-Wu-CV-EN.pdf' | relative_url }}" download>English CV (PDF)</a>
  <a class="btn" href="{{ '/files/Feiyang-Wu-CV-ZH.pdf' | relative_url }}" download lang="zh">中文简历（PDF）</a>
  <span class="content-updated">Updated November 2026 · 2 pages each</span>
</div>

## Current Position

**Ph.D. Student**, School of Science and Engineering, The Chinese University of Hong Kong, Shenzhen · September 2026–present. Supervised by Prof. Zhaoyu Zhang.

I work on semiconductor photonics, especially PCSEL device modeling, numerical verification, and automated design workflows.

## Education

**Ph.D. studies**, School of Science and Engineering, The Chinese University of Hong Kong, Shenzhen · September 2026–present.

**B.Sc. in Physics**, Taishan College, Shandong University · September 2021–June 2025. Taishan College honors physics track. GPA: 82.9/100.

## Research Experience

**PCSEL modeling, inverse design, and characterization** · CUHK-Shenzhen · August 2025–present

I joined the group as a research assistant in August 2025 and began my doctoral studies in September 2026.

- I modeled **band-edge modes in 940 and 980 nm GaAs PCSELs**. Using Python and Java to vary lattice period, hole shape, etch depth, and epitaxy in COMSOL and Lumerical FDTD, I tracked how wavelength and cavity quality factor (*Q*) changed at the Γ point. In a reference structure, the highest-*Q* modes had little overlap with the quantum wells. Their fields were concentrated in the substrate or buffer. [Mode profiles and convergence checks]({{ '/research/pcsel/' | relative_url }}#selected-validation)
- I developed a Python **finite-array coupled-wave solver** to determine where a mode loses optical power. I calculated lateral loss from the flux at the edges and resolved upward and downward radiation. To check these results, I varied the mesh and Fourier cutoff, then used field overlap to match modes on an independent grid. For the modes studied, lateral loss coefficients fell as the aperture grew.
- To study **current spreading in larger apertures**, I modeled the ITO layer, junction, and substrate return path. I compared continuous and segmented p-contacts at the same mean current density, using assumed sheet and contact resistances to estimate injection uniformity and Joule heating.
- I am co-first author on two studies of **1310 nm inverse design**. For the paper accepted to SIGKDD 2027, we compared seven deep Q-network configurations across four matched starts, with 83 FDTD evaluations per run. Designs selected by Dueling DQN had 25.8 times the mean simulated *Q* of the initial designs. In our Bayesian optimization preprint, we screened candidates by wavelength, beam divergence, and *Q*-fit reliability, then rebuilt selected designs in fresh FDTD models. [Papers and simulation results]({{ '/publications/' | relative_url }})
- I built a **photoluminescence setup** and helped measure spectra and beam profiles under optical and electrical pumping, as well as light–current–voltage curves for electrically driven devices. Across fabrication runs for optically pumped devices, I contributed to KLayout mask design and ICP etch tuning. I used SEM images to model how deviations in the etched hole shape affect optical modes.

**LN/LT waveguide mode analysis and phase matching** · Shandong University · January 2024–June 2025

Advised by Prof. Lei Wang. Built COMSOL models for thin-film lithium niobate and lithium tantalate ridge waveguides; studied geometry-dependent effective indices and phase-matching wavelengths.

**Memristor-based reservoir computing** · Shandong University · October 2022–October 2023

Advised by Prof. Limei Zheng. Processed text and speech datasets, implemented MATLAB training workflows, and debugged code for multimodal recognition and spatio-temporal learning.

**Black-hole accretion simulation** · Shanghai Astronomical Observatory, CAS · Summer 2022

Advised by Prof. Feng Yuan. Used the ZEUS hydrodynamics code to study gas accretion.

## Selected Software & Learning Resources

- **PCSEL computational tools:** CWT solvers, COMSOL–CWT batch workflows, and research-agent orchestration with recorded model assumptions and validation status.
- **NOEL experimental data system:** internal Node.js/Python/SQLite tools for process, experiment, and test records, incremental imports, batch comparisons, and traceable reports.
- **[PCSELBook & knowledge site](https://pcsel-knowledge-site.pages.dev/):** evolving technical notes and numerical teaching examples. **[Optical Lab](https://optical-lab-feiyang.pages.dev/):** interactive geometric and paraxial optics tools.

[More projects and tools]({{ '/projects/' | relative_url }})

## Conference Papers

1. L. Wen*, **F. Wu***, J. Yu*, C. Yuan, R. Li, and Z. Zhang. *When Every Simulation Counts: Value-Based Reinforcement Learning for Accelerated Photonics Inverse Design*. **SIGKDD 2027, accepted.** Co-first author. [arXiv:2607.23469](https://arxiv.org/abs/2607.23469)

## arXiv Preprints

1. J. Yu*, **F. Wu***, L. Wen*, C. Yuan, R. Li, and Z. Zhang. *Reliability-Aware Bayesian Optimization of 1310 nm PCSELs with FDTD Verification*. arXiv:2607.21772, 2026. Co-first author. [arXiv](https://arxiv.org/abs/2607.21772)

## Journal Articles

1. F. Nie, H. Fang, J. Wang, L. Zhao, C. Jia, S. Ma, **F. Wu**, et al. *An Adaptive Solid-State Synapse with Bi-Directional Relaxation for Multimodal Recognition and Spatio-Temporal Learning*. Advanced Materials, 2025, 37(17): 2412006. [DOI: 10.1002/adma.202412006](https://doi.org/10.1002/adma.202412006)

2. F. Nie, J. Wang, H. Fang, S. Ma, **F. Wu**, et al. *Ultrathin SrTiO₃-based oxide memristor with both drift and diffusive dynamics as versatile synaptic emulators for neuromorphic computing*. Materials Futures, 2023, 2(3): 035302. [DOI: 10.1088/2752-5724/ace3dc](https://doi.org/10.1088/2752-5724/ace3dc)

## Patent Application


1. Z. Zhang, **F. Wu**, S. Mao, and K. He. *Semiconductor Laser Automated Design Optimization Method and Storage Medium* (半导体激光器自动化设计优化方法及存储介质). CN patent application no. 202610820592.4, application date 2026-06-08; application accepted by CNIPA. Applicant: The Chinese University of Hong Kong, Shenzhen. Status: accepted application, not a granted patent.


## Awards

* 2023.07, **National Second Prize**, China Undergraduate Physics Experiment Competition
* 2022.10, **National Second Prize**, China Undergraduate Physics Academic Competition (CUPT)
* 2022.07, **Regional Second Prize**, CUPT East China Region
* 2023.10, **University First Prize**, Shandong University Special Award (Research & Innovation)
* 2024.10, **University Third Prize**, Shandong University Academic Award


## Skills

- **Modeling:** COMSOL, Lumerical FDTD; CWT, FDTD, FEM, PWEM, RCWA; mode analysis, parameter sweeps, and convergence checks.
- **Programming:** Python, MATLAB, Java APIs; scientific data workflows, solver automation, LaTeX, and Mathematica.
- **Laboratory:** photoluminescence, optical/electrical pumping, L-I-V and spectral/beam characterization; ICP, KLayout, and SEM analysis.

## Community & Languages

I share [physics notes on Zhihu](https://www.zhihu.com/people/fei-yu-33-8), contribute to the [Taishan Seminar](https://space.bilibili.com/1601830564), and co-founded the Physics Innovation and Competition Alliance at Shandong University.

Chinese (native); English: IELTS 6.5 overall (L: 6.0 / R: 6.5 / W: 6.0 / S: 6.5).
