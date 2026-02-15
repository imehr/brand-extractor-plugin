---
name: extract-brand
description: Extract a complete design system and brand identity from a URL. Produces validated design tokens, component replications, brand voice analysis, and a comprehensive brand document.
---

# Extract Brand Design System

Extract a complete, validated design system from the provided URL.

## Usage

```
/brand-extractor:extract-brand <url> [options]
```

## Arguments

- `$ARGUMENTS` — The target URL and optional flags

## Examples

```
/brand-extractor:extract-brand https://stripe.com
/brand-extractor:extract-brand https://linear.app --depth comprehensive --strictness strict
/brand-extractor:extract-brand https://airbnb.com --output-format docx --skip-voice
```

## Options

| Flag | Default | Description |
|---|---|---|
| `--depth` | `standard` | `quick` (homepage only), `standard` (3–5 pages), `comprehensive` (up to 20 pages) |
| `--strictness` | `standard` | Validation threshold: `strict` (0.90), `standard` (0.85), `lenient` (0.75) |
| `--output-format` | `html` | Output format: `html`, `markdown`, `docx`, `json` |
| `--max-iterations` | `3` | Max validation loop iterations per gate (1–5) |
| `--skip-voice` | `false` | Skip brand voice analysis |
| `--skip-validation` | `false` | Skip validation gates (faster, lower confidence) |
| `--target-framework` | `dtcg` | Token export format: `dtcg`, `css-variables`, `tailwind`, `scss`, `style-dictionary` |
| `--brand-name` | auto-detected | Override the auto-detected brand name |

## Pipeline

This command orchestrates the full extraction pipeline:

1. **Discovery & Reconnaissance** → Gate 1 validation
2. **CSS & Token Extraction** → Gate 2 validation
3. **Asset Extraction** → Gate 3 validation
4. **Content & Voice Analysis** (parallel with steps 2–3)
5. **AI Synthesis & Token Generation** → Gate 4 validation
6. **Component Replication & Visual Comparison** → Gate 5 validation (3-layer)
7. **SVG Logo Extraction & Design System HTML** — Extracts standalone SVG logo and generates a self-contained `design-system.html` showcasing the complete design system with live component demos
8. **Final Audit & Document Assembly**

Each gate uses the Validation Agent (generator-critic loop) to verify quality before proceeding. Failed gates trigger targeted remediation and re-extraction up to `--max-iterations` times.

## Workflow

1. Read the `brand-extraction` skill for methodology
2. Invoke the `extraction-agent` subagent to run the pipeline
3. At each gate, invoke the `validation-agent` subagent for independent review
4. On gate failure, parse remediation report and re-run the failing stage
5. After all gates pass, extract the SVG logo as a standalone file and generate `design-system.html`
6. Assemble the final markdown brand document with inline validation evidence
7. Output the brand document, design-system.html, SVG logo, design tokens, and validation report

## Dependencies

Install before first use:

```bash
pip install playwright beautifulsoup4 lxml Pillow pixelmatch tinycss2 colormath Jinja2 requests
playwright install chromium
```
