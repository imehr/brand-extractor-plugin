# W3C DTCG Schema Reference — 2025.10 Stable Specification

Reference for the Design Tokens Community Group (DTCG) token format. This specification defines a standard file format for representing design tokens.

## Specification Source

- **Spec URL:** https://tr.designtokens.org/format/
- **Version:** 2025.10 (stable)
- **File extension:** `.tokens.json`

## Token Properties

### Required

| Property | Description |
|---|---|
| `$value` | The token's value. Type depends on `$type`. |
| `$type` | The token's type. Must be a recognised DTCG type string. |

### Optional

| Property | Description |
|---|---|
| `$description` | Human-readable description of the token's purpose |
| `$extensions` | Vendor-specific extensions (namespaced) |

## Recognised Types

### Primitive Types

| Type String | `$value` Format | Example |
|---|---|---|
| `color` | CSS colour string | `"#635bff"`, `"oklch(0.55 0.15 270)"` |
| `dimension` | Number + unit | `"16px"`, `"1.5rem"` |
| `fontFamily` | String or array of strings | `"Inter"` or `["Inter", "sans-serif"]` |
| `fontWeight` | Number (100–900) or keyword | `400`, `"bold"` |
| `duration` | Number + time unit | `"200ms"`, `"0.3s"` |
| `cubicBezier` | Array of 4 numbers [P1x, P1y, P2x, P2y] | `[0.42, 0, 0.58, 1]` |
| `number` | Plain number | `1.25`, `0`, `100` |

### Composite Types

| Type String | `$value` Format |
|---|---|
| `shadow` | Object: `{offsetX, offsetY, blur, spread, color}` |
| `border` | Object: `{width, style, color}` |
| `gradient` | Array of gradient stop objects |
| `typography` | Object: `{fontFamily, fontSize, fontWeight, lineHeight, letterSpacing}` |
| `transition` | Object: `{duration, delay, timingFunction, property}` |

## Group Structure

Tokens are organised in nested groups. Groups are plain JSON objects that contain either tokens (objects with `$value`) or other groups.

```json
{
  "group-name": {
    "$description": "Optional group description",
    "token-name": {
      "$value": "...",
      "$type": "...",
      "$description": "..."
    },
    "nested-group": {
      "another-token": {
        "$value": "...",
        "$type": "..."
      }
    }
  }
}
```

## Naming Conventions

- Token names: `camelCase` or `kebab-case` (consistent within file)
- Group names: `camelCase` or `kebab-case`
- Semantic structure: `{category}.{concept}.{property}.{modifier}`
  - Example: `colour.brand.primary`, `spacing.scale.lg`, `typography.scale.h1`

## Aliasing (References)

Tokens can reference other tokens using the `{path.to.token}` syntax:

```json
{
  "colour": {
    "brand": {
      "primary": { "$value": "#635bff", "$type": "color" }
    },
    "interactive": {
      "default": { "$value": "{colour.brand.primary}", "$type": "color" }
    }
  }
}
```

## Validation Rules for Gate 4

1. **S-DTG-01:** File must parse as valid JSON
2. **S-DTG-02:** Every leaf node with `$value` must also have `$type` set to a recognised type string
3. **S-DTG-03:** File must include at minimum: colour group, typography group, spacing group, borderRadius group
4. **S-DTG-04:** At least 50% of tokens must have a `$description` field with non-empty text
