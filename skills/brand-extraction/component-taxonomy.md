# Component Taxonomy — Atomic Design Classification

Reference for identifying and classifying UI components during extraction. Based on Brad Frost's Atomic Design methodology, adapted for automated extraction.

## Atoms (Smallest Indivisible Elements)

| Component | Detection Selectors | Key Tokens to Extract |
|---|---|---|
| **Button — Primary** | `button.primary`, `[class*="btn-primary"]`, `a.cta` | background, colour, padding, border-radius, font-size, font-weight, shadow, hover/focus states |
| **Button — Secondary** | `button.secondary`, `[class*="btn-secondary"]`, `button[variant="outline"]` | border, background (transparent or subtle), colour |
| **Button — Ghost** | `button.ghost`, `[class*="btn-ghost"]`, `button.text` | colour, hover background, no border or transparent |
| **Button — Icon-only** | `button:has(svg):not(:has(span))`, `[class*="icon-btn"]` | size (width=height), padding, border-radius (often circular) |
| **Text Input** | `input[type="text"]`, `input[type="email"]`, `textarea` | height, padding, border, border-radius, font-size, placeholder colour, focus ring |
| **Select** | `select`, `[class*="dropdown"]`, `[role="listbox"]` | Same as text input plus chevron icon |
| **Checkbox** | `input[type="checkbox"]`, `[role="checkbox"]` | Size, border, border-radius, checked colour, check icon |
| **Radio** | `input[type="radio"]`, `[role="radio"]` | Size, border, border-radius (circular), selected fill |
| **Toggle/Switch** | `[class*="toggle"]`, `[class*="switch"]`, `[role="switch"]` | Track dimensions, thumb dimensions, active colour, transition |
| **Badge/Tag** | `[class*="badge"]`, `[class*="tag"]`, `[class*="chip"]` | padding, border-radius (pill), font-size (small), background, colour |
| **Avatar** | `[class*="avatar"]`, `img.avatar` | size, border-radius (circular), border |
| **Divider** | `hr`, `[class*="divider"]`, `[class*="separator"]` | border-style, border-colour, margin |
| **Tooltip** | `[class*="tooltip"]`, `[role="tooltip"]` | background (dark), colour (light), padding, border-radius, font-size, arrow |
| **Icon** | `svg`, `i[class*="icon"]`, `[class*="material-icons"]` | size, colour (stroke or fill), stroke-width |

## Molecules (Combinations of Atoms)

| Component | Detection Selectors | Sub-components |
|---|---|---|
| **Search Bar** | `form[role="search"]`, `[class*="search"]` | Input + icon + button |
| **Form Group** | `[class*="form-group"]`, `label + input`, `fieldset` | Label + input + helper text + error text |
| **Card** | `[class*="card"]`, `article`, `[class*="tile"]` | Image + heading + body + CTA + shadow/border |
| **Nav Item** | `nav a`, `[class*="nav-link"]`, `[class*="menu-item"]` | Text + optional icon + active/hover state |
| **Breadcrumb** | `[class*="breadcrumb"]`, `nav[aria-label="breadcrumb"]` | Links + separator (/ or >) |
| **Pagination** | `[class*="pagination"]`, `nav[aria-label="pagination"]` | Page numbers + prev/next + active state |
| **Tabs** | `[role="tablist"]`, `[class*="tabs"]` | Tab items + active indicator + content panel |
| **Alert/Banner** | `[role="alert"]`, `[class*="alert"]`, `[class*="banner"]` | Icon + text + optional close button + background colour |

## Organisms (Complex UI Sections)

| Component | Detection Selectors | Sub-components |
|---|---|---|
| **Navigation Bar** | `header nav`, `[class*="navbar"]`, `[role="navigation"]` | Logo + nav items + CTA + mobile menu toggle |
| **Hero Section** | `[class*="hero"]`, `section:first-of-type`, main > section:first-child | Heading + subheading + CTA(s) + background image/gradient |
| **Footer** | `footer`, `[class*="footer"]` | Logo + nav columns + social links + legal text |
| **Modal/Dialog** | `[role="dialog"]`, `[class*="modal"]` | Overlay + container + header + body + footer + close |
| **Sidebar Menu** | `aside nav`, `[class*="sidebar"]` | Nav items + sections + optional collapse |
| **Data Table** | `table`, `[role="grid"]`, `[class*="data-table"]` | Header row + body rows + sorting + pagination |
| **Pricing Table** | `[class*="pricing"]`, `[class*="plan"]` | Plan cards + feature lists + CTA + highlighted plan |
| **Feature Grid** | `[class*="features"]`, `[class*="benefits"]` | Cards/items in grid + icons + headings + descriptions |
| **Testimonial** | `[class*="testimonial"]`, `blockquote`, `[class*="review"]` | Quote + author + avatar + rating |

## Templates/Page-Level Patterns

| Pattern | What to Extract |
|---|---|
| **Grid System** | Column count, gutter width, container max-width, breakpoint behaviour |
| **Content Width** | Max-width of main content area, reading line length |
| **Header/Footer** | Fixed/sticky behaviour, height, z-index, background |
| **Sidebar Layout** | Width, collapse behaviour, breakpoint |
| **Section Spacing** | Vertical rhythm between page sections |

## Extraction Priority

For the replication validation (Gate 5), focus on these six components in order:

1. **Navigation bar** — High visibility, complex, tests layout + colour + typography
2. **Hero section** — Brand-defining, tests primary colours + heading typography
3. **Button set** — Atomic, should be pixel-perfect, tests core interactive tokens
4. **Card component** — Common molecule, tests shadow + spacing + radius + typography
5. **Footer** — Tests layout grid + link styles + secondary colours
6. **Form elements** — Tests input styling + focus states + spacing

## State Variations to Capture

For interactive components, extract these states:

| State | CSS Pseudo/Class | Priority |
|---|---|---|
| Default/Rest | — | Required |
| Hover | `:hover` | Required |
| Focus | `:focus`, `:focus-visible` | Required |
| Active | `:active` | Optional |
| Disabled | `:disabled`, `[aria-disabled="true"]` | Required |
| Loading | `[class*="loading"]`, `[aria-busy="true"]` | Optional |
| Error | `[class*="error"]`, `[aria-invalid="true"]` | Required (for forms) |
| Selected/Active | `[class*="active"]`, `[aria-selected="true"]` | Required (for nav/tabs) |
