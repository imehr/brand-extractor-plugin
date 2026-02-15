# Validation Rubric — Complete 5-Gate Criteria Reference

This document defines every validation criterion across all five gates. The Validation Agent evaluates against this rubric. Each criterion has an ID, pass condition, blocking status, and remediation action.

## Strictness Levels

| Level | Overall Threshold | Description |
|---|---|---|
| `strict` | 0.90 | Production-grade, no compromises |
| `standard` | 0.85 | Recommended default |
| `lenient` | 0.75 | Quick extraction, lower confidence |

---

## Gate 1 — Reconnaissance Validation

**When:** After Discovery & Reconnaissance completes.
**Purpose:** Ensure sufficient raw material to proceed with extraction.

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| R-01 | Page loaded successfully | HTTP 200, content >500 chars, no bot-detection block | YES | Retry with Firefox, increase timeout, try `--slow` |
| R-02 | Sufficient page diversity | ≥3 distinct page types for `standard` depth | YES | Crawl additional internal links, expand URL discovery |
| R-03 | Stylesheets accessible | ≥1 CSS stylesheet or inline style block parsed | YES | Check for CSS-in-JS, try computed style extraction |
| R-04 | Font sources identified | ≥1 font family detected (web font or system) | YES | Inspect `<link>` preconnects, `@font-face`, computed `font-family` |
| R-05 | Screenshots captured | Full-page at all 3 breakpoints without error | YES | Retry with increased stabilisation, dismiss cookie overlays |
| R-06 | Meta data extracted | `<title>`, ≥1 meta tag, favicon link present | NO | Advisory — proceed |
| R-07 | Brand resources search | Web search for brand guidelines executed | NO | Advisory — proceed with extraction-only |

**Pass:** All blocking (R-01 to R-05) must pass.

---

## Gate 2 — Token Extraction Validation

**When:** After CSS/DOM token extraction scripts complete.
**Purpose:** Ensure raw data is comprehensive, correctly structured, and represents the actual design system.

### Colour Validation

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| T-COL-01 | Primary brand colour(s) identified | ≥1 colour marked HIGH confidence | YES | Re-run with broader selector analysis; check logo SVG fills |
| T-COL-02 | Colour palette coverage | ≥5 intentional colours after noise filtering | NO | Analyse additional pages; check `:root` custom properties |
| T-COL-03 | Noise filtering applied | Palette excludes third-party/browser defaults | NO | Re-run confidence scorer with stricter thresholds |
| T-COL-04 | Semantic roles assigned | ≥3 categories populated (brand, neutral, text, background, feedback) | NO | LLM re-analyses palette with component usage context |
| T-COL-05 | Format consistency | All normalised to hex AND oklch | NO | Run normalisation script |
| T-COL-06 | Dark mode check | If `prefers-color-scheme` detected, dark palette extracted | NO | Re-run with dark mode flag |
| T-COL-07 | WCAG contrast pairs | ≥3 text/background pairs tested | NO | Run contrast checker on all text-on-background combinations |

### Typography Validation

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| T-TYP-01 | Primary font family identified | ≥1 font with source (Google Fonts, Adobe, custom) | YES | Inspect `<link>` preconnects, `@font-face`, computed styles |
| T-TYP-02 | Type scale extracted | ≥4 distinct font sizes | YES | Analyse more elements; check heading hierarchy |
| T-TYP-03 | Line heights captured | Line height for each type scale entry | NO | Extract computed `line-height` for each size |
| T-TYP-04 | Font weights catalogued | ≥2 distinct weights | NO | Check `font-weight` on headings, body, bold elements |
| T-TYP-05 | Heading hierarchy mapped | h1–h6 with size, weight, line-height | NO | Inspect each heading level on content pages |
| T-TYP-06 | Body text style defined | Font, size, weight, line-height, colour for body text | NO | Check `<p>`, `<li>`, `.body-text` computed styles |

### Spacing Validation

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| T-SPC-01 | Base unit detected | 4px or 8px base via GCD analysis | NO | Analyse padding/margin values across 20+ elements |
| T-SPC-02 | Spacing scale generated | ≥5 distinct values forming a scale | NO | Expand element sampling; include gap values |
| T-SPC-03 | Container max-width identified | Max content width detected | NO | Check `.container`, `main`, content wrapper max-width |
| T-SPC-04 | Grid system detected | Column count and gutter identified (if present) | NO | Check for CSS Grid/Flexbox patterns on layout elements |

**Pass threshold:** ≥0.85 overall (adjustable by strictness). All blocking items (T-COL-01, T-TYP-01, T-TYP-02) must pass.

---

## Gate 3 — Asset Extraction Validation

**When:** After asset extraction completes.
**Purpose:** Ensure logos and brand assets are captured.

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| A-01 | Logo extracted | ≥1 file, >50×50px resolution | YES | Broaden search: `<header> img`, `<a> svg`, `[aria-label*="logo"]` |
| A-02 | Logo format quality | SVG available (preferred) | NO | Check for inline SVG, SVG `<use>`, SVG background-image |
| A-03 | Favicon set | ≥1 favicon extracted | NO | Parse all `<link rel="icon">` and `manifest.json` |
| A-04 | Logo variation check | Dark mode alternate checked | NO | Apply dark theme class, re-check header logo `src` |
| A-05 | Icon library identified | Icon system noted or "none detected" | NO | Check icon font imports, SVG `<use>` refs, icon class patterns |

**Pass:** A-01 must pass. Minimum overall: 0.60.

---

## Gate 4 — Synthesis & Interpretation Validation

**When:** After LLM interpretation (curation, naming, voice analysis, token generation).
**Purpose:** Evaluate judgement quality, not just data completeness.

### Colour Curation

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| S-COL-01 | Palette is curated | Fewer colours than raw extraction | NO | Re-apply confidence filter; remove near-duplicates (ΔE < 3) |
| S-COL-02 | Naming follows convention | Semantic names: `{category}.{role}` | NO | Re-apply naming with industry standard conventions |
| S-COL-03 | Primary matches visual impression | `brand.primary` matches dominant colour in screenshots | YES | LLM re-evaluates against hero section, CTAs, logo |
| S-COL-04 | Neutral scale complete | Near-white to near-black, ≥5 steps | NO | Generate intermediate values |
| S-COL-05 | Contrast compliance documented | WCAG AA ratios for all text/background pairs | NO | Run contrast checker |

### Typography Curation

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| S-TYP-01 | Scale rationalised | Recognisable ratio (major third, perfect fourth, etc.) | YES | LLM suggests closest standard ratio |
| S-TYP-02 | Semantic names assigned | All sizes mapped (Display, H1–H6, Body, Caption, Label) | NO | Re-map using DOM heading hierarchy |
| S-TYP-03 | Responsive behaviour noted | `clamp()`, `vw` units, media query overrides documented | NO | Check for CSS `clamp()` or viewport-relative units |

### Brand Voice

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| S-VOI-01 | Tone dimensions rated | ≥4 dimensions on spectrum with evidence | NO | Re-analyse with more content samples |
| S-VOI-02 | Voice characteristics defined | 3–5 traits, each with example under 14 words | NO | Gather more text samples |
| S-VOI-03 | Language variant detected | AU/US/UK English identified with evidence | NO | Search for spelling variants: colour/color, analyse/analyze |
| S-VOI-04 | CTA patterns documented | ≥3 CTA examples with pattern analysis | NO | Scrape button text from all pages |
| S-VOI-05 | Content guidelines generated | ≥5 do's and ≥5 don'ts | NO | LLM generates from observed patterns |

### DTCG Token Format

| ID | Criterion | Pass Condition | Blocking | Remediation |
|---|---|---|---|---|
| S-DTG-01 | Valid JSON | Token file parses without error | YES | Fix JSON syntax |
| S-DTG-02 | DTCG schema compliance | All tokens have `$value`, correct `$type` | YES | Correct `$type` to DTCG 2025.10 spec types |
| S-DTG-03 | Completeness | Includes colour, typography, spacing, radius groups | NO | Add missing token groups |
| S-DTG-04 | Descriptions present | ≥50% of tokens have `$description` | NO | LLM generates descriptions |

**Pass threshold:** ≥0.80. Blocking: S-COL-03, S-TYP-01, S-DTG-01, S-DTG-02.

---

## Gate 5 — Visual Replication Validation (3-Layer)

**When:** After component replication from extracted tokens.
**Purpose:** If components built from tokens look like the originals, extraction is correct.

### Layer 1: Pixel Comparison (pixelmatch)

| ID | Component | Pass Threshold | Remediation |
|---|---|---|---|
| V-PIX-01 | Navigation bar | ≥85% similarity | Map differing regions to tokens; re-extract |
| V-PIX-02 | Hero section | ≥80% (content varies) | Separate layout vs. content similarity |
| V-PIX-03 | Button set | ≥90% (atomic, high accuracy) | Check padding, radius, font-size, colours |
| V-PIX-04 | Card component | ≥85% | Check shadow, padding, radius, typography |
| V-PIX-05 | Footer | ≥80% | Check layout grid, background, link styles |
| V-PIX-06 | Form elements | ≥85% | Check input height, padding, border, focus ring |

### Layer 2: Structural Comparison (LLM Visual Analysis)

| ID | Criterion | Scoring |
|---|---|---|
| V-STR-01 | Layout fidelity | MATCH (1.0), CLOSE (0.7), DIVERGENT (0.3), MISSING (0.0) |
| V-STR-02 | Colour accuracy | Same scale |
| V-STR-03 | Typography match | Same scale |
| V-STR-04 | Spacing rhythm | Same scale |
| V-STR-05 | Component completeness | Same scale |
| V-STR-06 | Brand impression | Same scale |

### Layer 3: Token Traceability

For each discrepancy found in Layers 1–2, produce:

```json
{
  "discrepancy": "Description of what does not match",
  "affected_component": "component_name",
  "affected_token": "token.path",
  "current_value": "extracted value",
  "expected_value": "correct value (from screenshot analysis)",
  "confidence": 0.0-1.0,
  "remediation": {
    "action": "UPDATE_TOKEN",
    "token_path": "token.path.$value",
    "new_value": "corrected value",
    "requires_re_replication": true
  }
}
```

**Pass thresholds:**
- Layer 1: Average score ≥0.83
- Layer 2: No MISSING on V-STR-06 (brand impression)
- Layer 3: All HIGH priority discrepancies have remediation actions

**Remediation loop:** Parse actions → apply token updates → re-replicate failed components only → re-validate → repeat up to max_iterations.

---

## Final Comprehensive Audit

Aggregates all gate results into a single audit JSON:

```json
{
  "audit_id": "brand-extract-{domain}-{date}",
  "source_url": "https://...",
  "extraction_date": "ISO8601",
  "total_iterations": { "gate_1": N, "gate_2": N, "gate_3": N, "gate_4": N, "gate_5": N },
  "final_scores": {
    "reconnaissance": 0.0-1.0,
    "token_extraction": 0.0-1.0,
    "asset_extraction": 0.0-1.0,
    "synthesis_quality": 0.0-1.0,
    "visual_replication": 0.0-1.0,
    "overall_confidence": 0.0-1.0
  },
  "coverage_summary": { ... },
  "unresolved_items": [ ... ],
  "human_review_recommended": true|false,
  "deliverable_confidence": "HIGH" | "MEDIUM" | "LOW"
}
```
