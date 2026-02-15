# Changelog

All notable changes to the Brand Extractor plugin will be documented in this file.

## [1.0.0] — 2026-01-30

### Added
- Initial release of the Brand Extractor Claude Code plugin
- **Commands:**
  - `/brand-extractor:extract-brand` — Full extraction pipeline with validation
  - `/brand-extractor:validate-extraction` — Standalone validation against existing extractions
- **Agents:**
  - `extraction-agent` — Generator agent for the extraction pipeline
  - `validation-agent` — Adversarial critic agent for quality assurance
- **Skills:**
  - `brand-extraction` — Core extraction methodology with validation rubric and component taxonomy
  - `design-tokens` — W3C DTCG 2025.10 token format and schema reference
  - `brand-voice` — Voice, tone, and content strategy analysis framework
  - `visual-validation` — Gate 5 three-layer comparison methodology (pixel, structural, traceability)
- **Scripts:**
  - `extract_tokens.py` — Playwright-based token extraction (reconnaissance, tokens, assets stages)
  - `screenshot_components.py` — Component screenshot capture from original and replica sources
  - `compare_visual.py` — Pixel comparison engine using pixelmatch
  - `pixel_compare.py` — Lightweight wrapper for Gate 5 Layer 1 validation
- **Hooks:**
  - PostToolUse hook for output JSON validation
- **Validation Architecture:**
  - 5-gate validation pipeline (Reconnaissance, Token, Asset, Synthesis, Visual Replication)
  - Generator-critic loop with circuit breaker (max 3 iterations per gate)
  - Machine-readable Gate Verdict JSON format
  - Structured remediation reports with targeted re-extraction
  - Three-layer visual validation (pixel comparison, LLM structural analysis, token traceability)
  - Final comprehensive audit with confidence scoring

### Architecture Specification
- Based on Brand Extractor Brief v2.0 (January 2026)
- Implements the Evaluator-Optimizer agentic pattern
- Aligned with Anthropic Claude Code plugin documentation (January 2026)
