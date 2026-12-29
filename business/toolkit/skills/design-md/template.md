# DESIGN.md: <project name>

How every page of <project> should look and feel. Agents read this before making or changing a page. Values come from <stylesheet path> on <date>. If this file and the CSS disagree, the CSS wins and this file gets fixed.

## 1. Visual theme and atmosphere
- **Character:** two or three concrete words (not "clean", "modern" or "premium").
- **World:** the place or material the product belongs to.
- **Density:** how much is on a screen, and how calm it is.
- **Where the richness goes:** the one or two places that carry colour and detail. Everything else stays quiet.
- **Signature:** one small detail only this product uses.

## 2. Colour palette and roles
| Token | Hex | Role |
|---|---|---|
| `--bg` | | Page background |
| `--panel` | | Cards |
| `--line` | | Hairline borders |
| `--ink` | | Primary text |
| `--soft` | | Secondary text |
| `--mute` | | Meta text |
| `--accent` | | Primary action, current item, focus |

Rules: where the accent may and may not appear; contrast of text on the accent.

## 3. Typography
- Heading family (and what actually renders):
- Body family (and what actually renders):
- Weights in use:
- Case:

| Use | Size / line height |
|---|---|
| h1 | |
| h2 | |
| Body | |
| Small / meta | |
| Labels | |

## 4. Components
For each: size, padding, radius, border, fill, text, and hover / focus / disabled states.
- Button (primary, secondary)
- Card
- Navigation
- Inputs
- Anything unique to this product

## 5. Layout and spacing
- Content width and page padding (desktop / phone):
- Space between sections:
- Spacing steps in use:
- Radius ladder:
- Usual section order on a page:

## 6. Depth and elevation
- How surfaces step up:
- Which things get shadows, and the exact shadow:

## 7. Do's and don'ts
Do:
-

Don't (each one names a real drift):
-

## 8. Responsive behaviour
| Breakpoint | What changes |
|---|---|
| | |

- Narrowest width that must not scroll sideways:
- Minimum tap target:
- Reduced motion:

## 9. Agent prompt guide
- One-line quick reference of the core values.
- Two or three ready prompts for common page work.
- Where the files and any generator live.
