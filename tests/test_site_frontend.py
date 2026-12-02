from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class FrontendContractTests(unittest.TestCase):
    def test_modern_stylesheet_is_loaded_after_legacy_styles(self):
        custom_head = read("_includes/head/custom.html")
        stylesheet_link = "/assets/css/wfy-modern.css"
        self.assertIn(stylesheet_link, custom_head)
        self.assertGreater(custom_head.index(stylesheet_link), custom_head.rindex("</style>"))

    def test_modern_stylesheet_defines_visual_and_responsive_contract(self):
        stylesheet = read("assets/css/wfy-modern.scss")
        required_fragments = (
            "--portal-bg",
            "--portal-accent",
            ".masthead",
            ".author__avatar img",
            ".section-index",
            ".portal-module",
            "@media (min-width: 1024px)",
            "@media (max-width: 720px)",
            ":focus-visible",
        )
        for fragment in required_fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, stylesheet)

    def test_editorial_layout_contract_covers_core_site_surfaces(self):
        stylesheet = read("assets/css/wfy-modern.scss")
        required_fragments = (
            "--portal-content-measure",
            ".page__content > h2",
            ".publication-card > :not(.publication-card__venue)",
            ".screen-frame",
            ".lightbox",
            ".research-direction-card:nth-child(even) .research-direction-card__media",
            ".archive__item-title",
            "position: sticky",
            "overflow-wrap: anywhere",
        )
        for fragment in required_fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, stylesheet)

    def test_home_hero_keeps_only_primary_navigation_actions(self):
        home = read("_pages/about.md")
        hero_start = home.index('<section class="profile-hero"')
        hero_end = home.index("</section>", hero_start)
        hero = home[hero_start:hero_end]

        self.assertEqual(hero.count('class="btn'), 2)
        self.assertIn("PCSEL Research", hero)
        self.assertIn("CV", hero)

    def test_pcsel_page_has_a_complete_section_index(self):
        page = (
            read("_pages/research-pcsel.md")
            + read("_includes/pcsel-project-portfolio.html")
            + read("_includes/research-portal-dashboard.html")
        )
        self.assertIn('class="section-index"', page)
        for target in (
            "pcsel-overview",
            "selected-validation",
            "research-threads",
            "local-projects",
            "pcsel-portal",
            "pcsel-system",
            "next-questions",
        ):
            with self.subTest(target=target):
                self.assertIn(f'href="#{target}"', page)
                self.assertIn(f'id="{target}"', page)

    def test_pcsel_stays_inside_research_information_architecture(self):
        navigation = read("_data/navigation.yml")
        research = read("_pages/research.md")
        pcsel = read("_pages/research-pcsel.md")

        self.assertIn('title: "Research"', navigation)
        self.assertNotIn('title: "PCSEL"', navigation)
        self.assertNotIn('title: "Projects"', navigation)
        self.assertIn("permalink: /research/pcsel/", pcsel)
        self.assertIn("'/research/pcsel/'", research)

    def test_home_prioritizes_research_over_dashboard_language(self):
        home = read("_pages/about.md")

        self.assertIn("PCSEL Research", home)
        self.assertNotIn("PCSEL Dashboard", home)
        self.assertNotIn("~300,000-character", home)

    def test_home_uses_a_compact_image_led_research_hierarchy(self):
        home = read("_pages/about.md")

        self.assertIn('class="home-facts"', home)
        self.assertEqual(home.count('class="home-fact"'), 4)
        self.assertIn('id="research-programs"', home)
        self.assertIn('class="home-research-grid"', home)
        self.assertEqual(home.count('<article class="home-research-card'), 3)
        for image in (
            "pcsel_device_concept.png",
            "memristor_reservoir_framework.png",
            "waveguide_phase_matching_ln_lt.png",
        ):
            with self.subTest(image=image):
                self.assertIn(image, home)

        self.assertNotIn("## Evidence Snapshot", home)
        self.assertNotIn("## Current PCSEL Workflow", home)
        self.assertNotIn("## Research Highlights", home)

    def test_home_removes_repeated_cv_and_workflow_sections(self):
        home = read("_pages/about.md")

        for fragment in (
            "## Selected Outputs",
            "## Research Approach",
            'class="home-output-list"',
            'class="home-community-strip"',
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, home)

        for removed_section in (
            "## How I Work",
            "## Research Trajectory",
            "## Education",
            "## Useful Links",
        ):
            with self.subTest(removed_section=removed_section):
                self.assertNotIn(removed_section, home)

    def test_research_index_is_a_concise_three_direction_map(self):
        research = read("_pages/research.md")

        self.assertEqual(research.count('<article class="research-direction-card">'), 3)
        self.assertIn("## Research Throughline", research)
        self.assertIn('class="research-throughline"', research)
        self.assertNotIn("## Method Transfer", research)
        self.assertNotIn("## Current Research Questions", research)

    def test_preprint_details_use_progressive_disclosure(self):
        publications = read("_pages/publications.md")

        self.assertEqual(publications.count('<details class="publication-detail">'), 2)
        self.assertEqual(publications.count("Result and evidence boundary"), 2)
        self.assertNotIn("## Software and Research Artifacts", publications)

    def test_pcsel_page_uses_seven_primary_sections(self):
        page = read("_pages/research-pcsel.md")
        rendered_sources = (
            page
            + read("_includes/pcsel-project-portfolio.html")
            + read("_includes/research-portal-dashboard.html")
        )
        index_start = page.index('<nav class="section-index"')
        index_end = page.index("</nav>", index_start)
        section_index = page[index_start:index_end]
        expected_targets = (
            "pcsel-overview",
            "selected-validation",
            "research-threads",
            "local-projects",
            "pcsel-portal",
            "pcsel-system",
            "next-questions",
        )

        self.assertEqual(section_index.count('href="#'), len(expected_targets))
        for target in expected_targets:
            with self.subTest(target=target):
                self.assertIn(f'href="#{target}"', section_index)
                self.assertIn(f'id="{target}"', rendered_sources)

        self.assertNotIn("## Public Evidence Map", page)
        self.assertNotIn("## Related Project Artifacts", page)
        self.assertNotIn("## Representative PCSEL Figures", page)

    def test_pcsel_local_project_map_is_complete_and_public_safe(self):
        page = read("_pages/research-pcsel.md")
        include = read("_includes/pcsel-project-portfolio.html")
        data = read("_data/pcsel_projects.yml")

        self.assertIn("pcsel-project-portfolio.html", page)
        self.assertIn('id="local-projects"', include)
        self.assertIn("site.data.pcsel_projects.core", include)
        self.assertNotIn("site.data.pcsel_projects.specialist", include)

        projects = (
            "PCSEL Paper Library",
            "pcsel-agent",
            "pcsel-cwt",
            "RLcomsol",
            "PCSELBook",
        )
        for project in projects:
            with self.subTest(project=project):
                self.assertIn(f'name: "{project}"', data)

        self.assertEqual(data.count('tier: "Canonical"'), 5)
        for removed_project in (
            "RLcode0427",
            "RLcode0427_COMSOL_holes",
            "FDTD Validation Package",
            "HH-3D-CWT-inppcsel",
        ):
            with self.subTest(removed_project=removed_project):
                self.assertNotIn(removed_project, data)
                self.assertNotIn(removed_project, include)

        for private_path_marker in ("C:\\\\", "D:\\\\", "\\\\\\\\Z4pro"):
            with self.subTest(private_path_marker=private_path_marker):
                self.assertNotIn(private_path_marker, data)

    def test_pcsel_project_map_images_exist(self):
        data = read("_data/pcsel_projects.yml")
        image_paths = []
        for line in data.splitlines():
            stripped = line.strip()
            if stripped.startswith('image: "/'):
                image_paths.append(stripped.removeprefix('image: "/').removesuffix('"'))

        self.assertEqual(len(image_paths), 5)
        for image_path in image_paths:
            with self.subTest(image_path=image_path):
                self.assertTrue((ROOT / image_path).exists())

    def test_pcsel_supporting_evidence_uses_disclosures(self):
        dashboard = read("_includes/research-portal-dashboard.html")
        page = read("_pages/research-pcsel.md")

        self.assertGreaterEqual(
            dashboard.count('<details class="evidence-disclosure"'), 4
        )
        for target in (
            "pcsel-library",
            "rlcomsol",
            "cwt-reproduction",
            "dailybrief-radar",
        ):
            with self.subTest(target=target):
                self.assertIn(f'id="{target}"', dashboard)
        self.assertIn('id="hx1-sweep"', dashboard)
        self.assertIn("COMSOL / FDTD", dashboard)
        self.assertIn('class="agent-report-disclosure"', page)

    def test_hierarchy_components_have_responsive_styles(self):
        stylesheet = read("assets/css/wfy-modern.scss")
        for selector in (
            ".home-facts",
            ".home-research-grid",
            ".home-research-card",
            ".pcsel-program-overview",
            ".pcsel-project-grid",
            ".pcsel-project-card",
            ".evidence-disclosure",
            ".agent-report-disclosure",
        ):
            with self.subTest(selector=selector):
                self.assertIn(selector, stylesheet)

    def test_long_portal_status_tokens_wrap_inside_kpi_cards(self):
        stylesheet = read("assets/css/wfy-modern.scss")

        self.assertIn(
            ".portal-kpi-card p {\n  overflow-wrap: anywhere;",
            stylesheet,
        )

    def test_pcsel_page_contains_evidence_bounded_validation_cases(self):
        page = read("_pages/research-pcsel.md")
        required_fragments = (
            'id="selected-validation"',
            'class="validation-case-grid"',
            "Mode-localization gate",
            "Boundary and convergence audit",
            "SCH400 candidate rejection",
            "Fabrication-morphology screen",
            "Literature reproduction ladder",
            "Diagnostic only",
            "Full-wave result",
            "Surrogate screening",
            "No-go",
            "Cross-solver check",
            "screen-reject",
        )
        for fragment in required_fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, page)

        for image in (
            "apl2018_mode_localization_progression.png",
            "hx1_buffer_convergence.svg",
            "sch400_failure_modes.png",
            "hx1_uniformity_morphology_screen.png",
            "sch_mode_fde_profile.png",
        ):
            with self.subTest(image=image):
                self.assertTrue((ROOT / "images" / "research" / "validation" / image).exists())

        morphology_marker = "hx1_uniformity_morphology_screen.png"
        morphology_image = page.index(morphology_marker)
        morphology_article = page.rfind("<article", 0, morphology_image)
        self.assertIn(
            "validation-case--wide", page[morphology_article:morphology_image]
        )

    def test_home_has_compact_recognition_and_community_section(self):
        home = read("_pages/about.md")
        for fragment in (
            "Recognition & Community",
            "National Second Prize",
            "50,000+ views",
            "Taishan Seminar",
            "Physics Innovation Alliance",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, home)

    def test_portal_uses_evidence_progress_language(self):
        dashboard = read("_includes/research-portal-dashboard.html")
        self.assertIn("Evidence &amp; progress", dashboard)
        self.assertNotIn("research evidence dashboard", dashboard)
        self.assertIn("standardized analyses", dashboard)
        self.assertIn("auto-promoted design priors", dashboard)

    def test_sidebar_uses_confirmed_contact_email(self):
        config = read("_config.yml")
        self.assertIn('email            : "fywu2003@gmail.com"', config)

    def test_pcsel_papers_are_source_linked_and_evidence_bounded(self):
        publications = read("_pages/publications.md")
        pcsel = read("_pages/research-pcsel.md")
        home = read("_pages/about.md")
        cv = read("_pages/cv.md")

        for arxiv_id in ("2607.23469", "2607.21772"):
            with self.subTest(arxiv_id=arxiv_id):
                self.assertIn(arxiv_id, publications)
                self.assertIn(arxiv_id, pcsel)
                self.assertIn(arxiv_id, home)
                self.assertIn(arxiv_id, cv)

        self.assertEqual(publications.count("Co-first author"), 2)
        self.assertIn("have not yet been fabricated", publications)
        self.assertIn("not measured laser performance", publications)
        self.assertIn("2 journal papers + 1 conference paper", home)

    def test_pcsel_preprint_figures_exist(self):
        for image in (
            "value_rl_matched_comparison.png",
            "bo_reliability_workflow.png",
        ):
            with self.subTest(image=image):
                self.assertTrue(
                    (ROOT / "images" / "research" / "preprints" / image).exists()
                )

    def test_internal_build_files_are_excluded_from_public_site(self):
        config = read("_config.yml")
        for path in ("scripts", "tests", "docs/superpowers"):
            with self.subTest(path=path):
                self.assertRegex(config, rf"(?m)^  - {path}$")

    def test_key_research_information_remains_present(self):
        pages = "\n".join(
            read(path)
            for path in (
                "_pages/about.md",
                "_pages/research.md",
                "_pages/research-pcsel.md",
                "_pages/research-memristor.md",
                "_pages/research-waveguide.md",
                "_pages/projects.md",
                "_pages/publications.md",
            )
        )
        required_terms = (
            "GaAs Photonic Crystal Surface-Emitting",
            "pcsel-agent",
            "PCSELBook",
            "codex-for-comsol-lumerical",
            "RLcode",
            "RLcomsol",
            "PCSEL Paper Library",
            "Memristor-Based Reservoir Computing",
            "LN/LT Waveguide Mode Analysis",
            "CN 202610820592.4",
            "Advanced Materials",
            "Materials Futures",
        )
        for term in required_terms:
            with self.subTest(term=term):
                self.assertIn(term, pages)

    def test_custom_head_removes_conflicting_legacy_inline_rules(self):
        custom_head = read("_includes/head/custom.html")
        for legacy_token in ("--wfy-ink", "--wfy-accent", ".pcsel-agent-map__item"):
            with self.subTest(legacy_token=legacy_token):
                self.assertNotIn(legacy_token, custom_head)

    def test_stylesheet_is_balanced_and_ruby_sass_compatible(self):
        stylesheet = read("assets/css/wfy-modern.scss")
        self.assertTrue(stylesheet.startswith("---\n---\n"))
        self.assertEqual(stylesheet.count("{"), stylesheet.count("}"))
        for unsupported in ("color-mix(", "@layer ", ":has(", ":is(", ":where("):
            with self.subTest(unsupported=unsupported):
                self.assertNotIn(unsupported, stylesheet)

    def test_notes_and_cv_use_unified_structured_layouts(self):
        notes = read("_pages/year-archive.html")
        cv = read("_pages/cv.md")
        scripts = read("_includes/scripts.html")

        self.assertIn('class="note-filter-bar"', notes)
        self.assertEqual(notes.count('class="zhihu-note-grid"'), 1)
        self.assertIn('class="cv-timeline"', cv)
        self.assertIn('class="cv-pub-list"', cv)
        self.assertIn("/assets/js/site-enhance.js", scripts)
        self.assertTrue((ROOT / "assets" / "js" / "site-enhance.js").exists())

    def test_split_rail_architecture_is_wired_across_home_and_long_pages(self):
        home = read("_pages/about.md")
        pcsel = read("_pages/research-pcsel.md")
        software = read("_includes/software-list.html")
        publications = read("_pages/publications.md")
        cv = read("_pages/cv.md")
        stylesheet = read("assets/css/wfy-modern.scss")

        for token in ('class="home-split"', 'class="home-rail"', 'class="rail-nav"', 'class="home-stream"'):
            with self.subTest(home_token=token):
                self.assertIn(token, home)

        for name, content in (
            ("pcsel", pcsel),
            ("software", software),
            ("publications", publications),
            ("cv", cv),
        ):
            for token in ('class="doc-split"', 'class="doc-rail"', 'class="doc-stream"'):
                with self.subTest(page=name, token=token):
                    self.assertIn(token, content)

        for selector in (".home-split", ".home-rail", ".rail-nav", ".doc-split", ".doc-rail", ".doc-rail-nav"):
            with self.subTest(selector=selector):
                self.assertIn(selector, stylesheet)


if __name__ == "__main__":
    unittest.main()
