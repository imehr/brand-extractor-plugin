# Brand Extractor Plugin

Claude Code plugin that extracts complete design systems and brand identities from any URL. Uses a generator-critic validation loop with 5 quality gates to produce production-ready design tokens, component replications, and brand voice analysis.

## Installation

### Via Marketplace

```bash
# Add the marketplace (if not already added)
/plugin marketplace add imehr/imehr-marketplace

# Install the plugin
/plugin install brand-extractor@imehr-marketplace
```

### Direct Install

```bash
/plugin install imehr/brand-extractor-plugin
```

## Dependencies

The extraction scripts require Python packages and Playwright:

```bash
pip install playwright beautifulsoup4 lxml Pillow pixelmatch tinycss2 colormath Jinja2 requests
playwright install chromium
```

## Commands

### `/brand-extractor:extract-brand`

Full 8-stage extraction pipeline with 5-gate validation:

```bash
/brand-extractor:extract-brand https://example.com
/brand-extractor:extract-brand https://example.com --brand-name "Acme Corp" --depth 3
```

**Pipeline Stages:**
1. Discovery & Reconnaissance (Gate 1)
2. CSS & Token Extraction (Gate 2)
3. Asset Extraction (Gate 3)
4. Content & Voice Analysis
5. AI Synthesis & Token Generation (Gate 4)
6. Component Replication (Gate 5)
7. SVG Logo Extraction & Design System HTML
8. Final Document Assembly

### `/brand-extractor:validate-extraction`

Run the 5-gate validation pipeline against existing extractions without re-extracting:

```bash
/brand-extractor:validate-extraction ./docs/acme/extraction/
```

## Architecture

**Generator-Critic Loop:**
- **Extraction Agent** (generator) produces outputs for each pipeline stage
- **Validation Agent** (critic) evaluates against strict 5-gate rubric
- Failures trigger targeted remediation with circuit breaker (max 3 iterations)

**5 Quality Gates:**
| Gate | Focus | Pass Threshold |
|------|-------|----------------|
| Gate 1 | Reconnaissance | 5 blocking criteria |
| Gate 2 | Token Extraction | >= 0.85 |
| Gate 3 | Asset Extraction | >= 0.60 + logo required |
| Gate 4 | Synthesis & Interpretation | >= 0.80 |
| Gate 5 | Visual Replication (3-layer) | >= 0.83 avg |

## Output

The plugin produces:

```
extraction/
├── tokens.json              # W3C DTCG 2025.10 design tokens
├── css-variables.css         # CSS custom properties
├── design-system.html        # Self-contained visual showcase
├── {brand}-logo.svg          # Standalone SVG logo
├── brand-document.md         # Comprehensive brand guide
├── voice-analysis.json       # Tone, voice, CTA patterns
├── metadata.json             # Extraction metadata
├── screenshots/              # Desktop, tablet, mobile captures
├── components/               # Replicated HTML/CSS components
└── validation/               # Gate verdict reports
```

## Skills

| Skill | Description |
|-------|-------------|
| `brand-extraction` | Core extraction methodology, validation rubric, component taxonomy |
| `design-tokens` | W3C DTCG 2025.10 token format and schema reference |
| `visual-validation` | Gate 5 three-layer comparison (pixel, structural, traceability) |
| `brand-voice` | Voice, tone, and content strategy analysis |

## Scripts

| Script | Purpose |
|--------|---------|
| `extract_tokens.py` | Playwright-based token extraction (recon, tokens, assets) |
| `screenshot_components.py` | Component screenshot capture |
| `compare_visual.py` | Pixel comparison engine (pixelmatch) |
| `pixel_compare.py` | Lightweight Gate 5 Layer 1 validator |

## License

MIT
