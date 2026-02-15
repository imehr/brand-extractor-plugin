---
name: validate-extraction
description: Run validation gates against an existing brand extraction. Use when you have already extracted tokens and want to re-validate, or when validating a manually created design token file against a source URL.
---

# Validate Brand Extraction

Run the 5-gate validation pipeline against an existing extraction without re-extracting.

## Usage

```
/brand-extractor:validate-extraction <extraction-dir> [options]
```

## Arguments

- `$ARGUMENTS` — Path to the extraction output directory and optional flags

## Examples

```
/brand-extractor:validate-extraction ./brand-output/stripe/
/brand-extractor:validate-extraction ./tokens/ --source-url https://stripe.com --gates 4,5
/brand-extractor:validate-extraction ./brand-output/ --strictness strict --report-only
```

## Options

| Flag | Default | Description |
|---|---|---|
| `--source-url` | from metadata | Original URL for screenshot comparison (required for Gate 5) |
| `--strictness` | `standard` | Threshold: `strict` (0.90), `standard` (0.85), `lenient` (0.75) |
| `--gates` | `1,2,3,4,5` | Comma-separated list of gates to run |
| `--report-only` | `false` | Generate validation report without remediation |
| `--max-iterations` | `3` | Max remediation loops per gate |
| `--output-format` | `json` | Report format: `json`, `markdown`, `html` |

## Expected Input Structure

The extraction directory should contain:

```
extraction-dir/
├── tokens.json              # DTCG design tokens
├── css-variables.css        # CSS custom properties
├── screenshots/             # Original site screenshots
│   ├── desktop-full.png
│   ├── tablet-full.png
│   └── mobile-full.png
├── components/              # Replicated component HTML/CSS
│   ├── nav.html
│   ├── hero.html
│   ├── button-set.html
│   ├── card.html
│   ├── footer.html
│   └── form.html
├── assets/                  # Extracted logos and icons
│   ├── logo-primary.svg
│   └── favicon.png
├── voice-analysis.json      # Brand voice analysis output
└── metadata.json            # Extraction metadata
```

## Workflow

1. Read the `visual-validation` skill for gate rubrics and comparison methodology
2. Load existing extraction data from the specified directory
3. Invoke the `validation-agent` subagent for each specified gate
4. Produce a structured validation report (machine-readable JSON + human-readable summary)
5. If `--report-only` is false, invoke remediation for any failed gates
