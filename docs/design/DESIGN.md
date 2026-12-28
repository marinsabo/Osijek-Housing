# Stanopis — Design System (direction "Tinta")

Status: v1, December 2026. Owner of the web pages: Polić. Reviewer: Marin.
Brand rules (colours, fonts, logo, voice) are fixed and are **not** changed here. This file defines the UI inside the brand.
Language of this file: English. Language of the UI: Croatian only (`<html lang="hr">`). All example UI text below is Croatian.
Visual reference: `docs/design/mockups-1-studenti.html` (style guide + student pages). All prices, distances and reviews in it are sample data marked *primjer*.

---

## 1. The idea in one line

**Stanopis is a dark ink frame around plain paper: facts first, a key tag only where it labels something, and the tenant's own words in handwriting.**

### Always
- Put the fact first: price, m², minutes, a year. A line without a fact is cut.
- Use flat fills, 2 px tinta borders, square corners.
- Put every tenant's words in a `.note` with the low quote mark „ and who wrote it and how it was checked.
- Show the list first. The map is a second way of looking at the same list.
- Make every page work as plain HTML forms and links before any JavaScript.
- Write buttons that say what happens (*Spremi pretragu*).
- Use *ti* for students and *Vi* for landlords.
- Mark sample data *primjer* in mockups.

### Never
- Gradients, glows, soft shadows, rounded corners (except the key ring circle), emoji, stock photos.
- Caveat outside tenant notes.
- mjed as text on papir or kartica.
- Red for anything except "pay attention" (above-average price, errors, destructive action).
- More than one mjed accent per view (the logo mark is not counted).
- English housing words (*rent*, *flat*, *deal*) and the word *gazda* in our own voice.
- Icons without text next to them.
- Slogans in the UI.

---

## 2. Colours

Brand colours (fixed):

| Token | Hex | Use |
|---|---|---|
| `--tinta` | `#1f2a44` | Text, header, hero band, borders, primary button |
| `--papir` | `#ece6d6` | Page background |
| `--kartica` | `#fbfaf6` | Cards, inputs, panels on papir |
| `--mjed` | `#b8892b` | The one accent per view, **only on tinta** (and the logo) |
| `--upozorenje` | `#b23a2a` | Above-average price, errors, destructive action. Nothing else. |

Derived UI colours (all are justified and contrast-checked below):

| Token | Hex | Why it exists | Where |
|---|---|---|---|
| `--tinta-hover` | `#2e3d63` | Lighter tinta for hover on dark fills | primary button hover |
| `--tekst-prigusen` | `#55607a` | Muted text, 5.0:1 on papir | hints, meta lines, captions |
| `--tekst-prigusen-na-tinti` | `#cfc9b8` | Muted text on dark | footer-less dark bands, meta on tinta |
| `--upozorenje-svijetlo` | `#ff9d8f` | Red does not reach 3:1 on tinta, so a lighter red | "above average" text on a tinta panel |
| `--uspjeh` | `#2f6b3f` | Success text and border (green is not a brand colour, so it is used only for success) | flash success, saved states |
| `--ploha` | `#d8d0b8` | Placeholder for photos, land colour on the map | `.photo--empty`, map background |
| `--rijeka` | `#a9b4c6` | River Drava on the static map | map graphics only |
| `--onemogucen-bg` | `#dcd6c5` | Disabled control fill | disabled button/input |
| `--onemogucen-tekst` | `#6b7388` | Disabled text (exempt from contrast by WCAG, still legible) | disabled controls |

### States
| State | Rule |
|---|---|
| Hover (primary) | background `--tinta-hover` |
| Hover (secondary, link) | background `--papir` (secondary) / underline thickness 3 px (link) |
| Active | translate nothing; background `--tinta`, border stays; text underline off |
| Focus | `outline: 3px solid var(--tinta); outline-offset: 2px`. On tinta backgrounds: `outline-color: var(--papir)` |
| Disabled | `--onemogucen-bg` fill, `--onemogucen-tekst` text, `cursor: not-allowed`, plus the word in the label if needed |
| Error | border `--upozorenje` (2 px) **and** an error text with the text "Greška:" prefix **and** the warning icon (never colour alone) |
| Success | border `--uspjeh`, text `--tinta` on `--kartica`, check icon |

### Map pins
| Pin | Fill | Outline |
|---|---|---|
| Listing | `--tinta` | 3 px `--kartica` |
| Selected / hovered listing | `--mjed` | 3 px `--tinta` |
| Faculty | `--kartica` | 3 px `--tinta` (square, to tell it from listings) |

The selected pin is the one mjed accent on the search page.

### Contrast (WCAG 2.2 AA: text 4.5:1, large text 3:1, UI shapes 3:1)
| Text | Background | Ratio | Use |
|---|---|---|---|
| tinta | papir | 11.4 | body |
| tinta | kartica | 13.6 | body on cards |
| papir | tinta | 11.4 | header, band |
| papir | tinta-hover | 8.6 | button hover |
| tekst-prigusen | papir | 5.0 | captions |
| tekst-prigusen | kartica | 6.0 | captions on cards |
| tekst-prigusen-na-tinti | tinta | 8.6 | meta on dark |
| upozorenje | kartica | 5.7 | error, above-average |
| upozorenje | papir | 4.8 | error on page |
| upozorenje-svijetlo | tinta | 7.1 | alert on dark |
| uspjeh | kartica | 6.1 | success |
| uspjeh | papir | 5.1 | success on page |
| mjed | tinta | 4.5 | headline accent (large text only, ≥ 22 px bold) |
| tinta | ploha | 9.2 | text on placeholders |
| mjed | papir | 2.5 | **FORBIDDEN** as text |

Dark mode: **not in MVP.** Tokens are CSS custom properties, so a dark theme can be added later without rewriting components.

---

## 3. Typography

### Fonts
- **Archivo**: weights 400, 500, 600, 700, 800, 900. Headings, prices, numbers 800–900. Text 400–600.
- **Caveat**: weights 600 (and 700 for the signature line). **Only** inside `.note__quote`.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&family=Caveat:wght@600;700&display=swap" rel="stylesheet">
```
Fallbacks: `--font-text: "Archivo", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;` `--font-hand: "Caveat", "Segoe Print", cursive;`

### Base size
`html { font-size: 106.25%; }` makes `1rem = 17 px` for everyone (decided: one size for students and landlords). All sizes below are in `rem`.

### Scale
| Element | Font / weight | Phone | Desktop (≥ 960 px) | Line height | Letter spacing |
|---|---|---|---|---|---|
| Wordmark | Archivo 900 | 1.5rem (≈25 px) | 1.5rem | 1 | −0.04em |
| h1 (page title) | Archivo 900 | 1.75rem (≈30 px) | 2.5rem (≈42 px) | 1.1 | −0.03em |
| h2 (section) | Archivo 800 | 1.375rem (≈23 px) | 1.625rem (≈28 px) | 1.15 | −0.02em |
| h3 (block title) | Archivo 800 | 1.2rem (≈20 px) | 1.2rem | 1.2 | −0.01em |
| Price, large | Archivo 900 | 1.875rem (≈32 px) | 2.375rem (≈40 px) | 1 | −0.02em |
| Price, card | Archivo 900 | 1.625rem (≈28 px) | 1.625rem | 1 | −0.02em |
| Body | Archivo 400 | 1rem (17 px) | 1rem | 1.5 | 0 |
| Strong / label | Archivo 600–700 | 1rem | 1rem | 1.3 | 0 |
| Small (hint, meta) | Archivo 500 | 0.875rem (≈15 px) | 0.875rem | 1.4 | 0 |
| Tag text | Archivo 600 | 0.875rem | 0.875rem | 1.2 | 0 |
| Tenant quote | Caveat 600 | 1.5rem (≈25 px) | 1.5rem | 1.2 | 0 |
| Button | Archivo 700 | 1rem | 1rem | 1.2 | 0 |

Minimum text size anywhere: 0.875rem (≈15 px). No uppercase labels.

### Numbers and prices
- Format: `380 €`, `1.250 €` (dot for thousands, comma for decimals, a **non-breaking space** before `€`, `m²`, `km`, `min`): `380&nbsp;€`, `38&nbsp;m²`, `1,5&nbsp;km`.
- Prices are **per month, rent only**. Write `380 € / mj.` in cards and `380 € po mjesecu` in the detail band.
- Use `font-variant-numeric: tabular-nums;` on prices, m², distances and tables.
- Ratings: `4,3 / 5` with a comma.
- Dates: `12. 3. 2027.`. Academic years: `2024/25`.
- Max line length: `68ch` for running text. Cards and form fields have their own widths.

---

## 4. Layout and spacing

### Breakpoints (mobile first, `min-width`)
| Name | Width | What changes |
|---|---|---|
| base | 0–639 px | one column, `Izbornik` menu, filters in `<details>` |
| `--bp-m` | ≥ 640 px | cards in 2 columns, forms may use 2-column rows |
| `--bp-l` | ≥ 960 px | full header nav, horizontal filter bar, two-column listing page |

Custom properties cannot be used in media queries, so write the numbers: `@media (min-width: 640px)` and `@media (min-width: 960px)`.

### Container and grid
- `.container`: `max-width: 1216px; margin-inline: auto; padding-inline: 16px;` (≥ 640 px: 32 px).
- Grid: CSS Grid with `gap: var(--s-4)`; two columns `1fr 1fr` for cards; listing page `1.4fr 1fr`.
- Form pages: `.container--narrow` = `max-width: 36rem`. Text pages: `max-width: 68ch`.

### Spacing scale
| Token | Value |
|---|---|
| `--s-1` | 4 px (0.25rem) |
| `--s-2` | 8 px (0.5rem) |
| `--s-3` | 12 px (0.75rem) |
| `--s-4` | 16 px (1rem) |
| `--s-5` | 24 px (1.5rem) |
| `--s-6` | 32 px (2rem) |
| `--s-7` | 48 px (3rem) |
| `--s-8` | 64 px (4rem) |

- Section padding: `--s-5` vertical on phone, `--s-6` on desktop; the dark band `--s-6` / `--s-7`.
- Between a label and its field: `--s-1`. Between fields: `--s-4`. Inside cards: `--s-4`.

### Page templates
| Template | Used by |
|---|---|
| **T1 Band + sections** | Početna |
| **T2 Filters + map strip + grid** | Pretraga |
| **T3 Detail band + two columns** | Oglas, Profil stanodavca |
| **T4 Narrow form** | login, forms, Moj račun, Napiši/Prijavi recenziju |
| **T5 Text** | O projektu, Pravila privatnosti, errors |
| **T6 Dashboard list** | Moji stanovi, Javi mi, Moderacija |

---

## 5. Borders, corners, elevation, textures

- Border: `--border: 2px solid var(--tinta);` on cards, inputs, buttons, tags (where outlined), map frame.
- Corners: `border-radius: 0` everywhere. **One exception**: the key ring circle inside `.note` (`border-radius: 50%`, 14 px).
- Elevation: **none.** No `box-shadow`, no `filter`. Layers are separated by borders and fill (papir → kartica → tinta). Sticky bars have a 2 px top (or bottom) border.
- Textures: none. Flat fills only. No gradients (including `repeating-linear-gradient`).
- Dashed border: `2px dashed var(--tinta)` only for tenant notes and for "not yet" states (archived badge, empty drop areas).
- Arrow-ended tag: `clip-path: polygon(0 0, calc(100% - 9px) 0, 100% 50%, calc(100% - 9px) 100%, 0 100%);`
- Missing photo: flat `--ploha` with the text *Nema fotografije* in tinta.

Motion: `transition: background-color 120ms, border-color 120ms, color 120ms;` and nothing else. `@media (prefers-reduced-motion: reduce) { * { transition: none !important; scroll-behavior: auto !important; } }`

---

## 6. Logo and icons

### Logo
- Header is **tinta**, so use the **main version**: brass mark + papir wordmark *stanopis* (Archivo 900, lowercase, −0.04em). Inline the exact SVG from the brand file (main version) in `base.html`.
- Mark height in the header: 30 px (phone 28 px). Minimum 16 px.
- Clear space: at least the width of the string loop (≈ 8 px) on all sides. Gap mark ↔ wordmark: 10 px.
- Use the **light version** (tinta mark) only on papir/kartica (emails, print, error pages without header).
- Don't recolour, rotate or put the logo on photos.
- Favicon: the main mark, brass on tinta square, 32×32 and 180×180 (apple-touch). Prepared as `favicon.svg`.

### Icons
- Set: **Lucide** (ISC licence). Copy the SVGs into the HTML; no icon font, no library.
- Size: 20 px next to text (`1.25rem`), 24 px alone in a button with text under it. `stroke-width: 2`, `stroke: currentColor`, `fill: none`. Override to match brand: `stroke-linecap: square; stroke-linejoin: miter;`
- Allowed set (10): `map-pin`, `map`, `search`, `menu`, `chevron-down`, `check`, `triangle-alert`, `arrow-right`, `x`, `bell`.
- **Icons always have text next to them** (visible text, or `visually-hidden` text for the accessible name in the one case of `x` close). The SVG gets `aria-hidden="true"`.
- No icon decides meaning alone: an error has the icon **and** the words *Greška:*.

---

## 7. Components

Class naming: BEM-lite, `block`, `block__element`, `block--modifier`. All components live in `base.css`.

### Buttons — `.btn`
Anatomy: optional icon (20 px) + label. Height min **44 px**, padding `10px 20px`, border 2 px, font Archivo 700.
| Variant | Fill / text / border | Use |
|---|---|---|
| `.btn` (primary) | tinta / papir / tinta | one per view: *Traži stan*, *Objavi oglas* |
| `.btn--secondary` | kartica / tinta / tinta | *Spremi pretragu*, *Otkaži* |
| `.btn--danger` | kartica / upozorenje / upozorenje | *Izbriši račun*, *Arhiviraj oglas* |
| `.btn--link` | none / tinta, underline 2 px | *Prikaži sve recenzije*, *Pošalji novi kod* |
States: hover, focus, disabled as in section 2. A button that submits a form is `<button type="submit">`; a button that only goes somewhere is `<a class="btn">`.
Do: one primary per view, label = what happens. Don't: *Pošalji*, *OK*, two primaries side by side.

### Inputs — `.field`, `.input`, `.select`, `.textarea`
Anatomy: `.field` > `label.field__label` + optional `.field__hint` + control + optional `.field__error`.
- Control: height min 44 px, padding `10px 12px`, border 2 px tinta, fill kartica, font 1rem.
- Label above the control, always visible (never a placeholder as label). Hint 0.875rem `--tekst-prigusen`.
- Suffix text (`€`, `km`, `m²`) sits **inside** the field's right side (or in the label: *Cijena do (€ po mjesecu)*).
- Error state: border upozorenje; `.field__error` below: icon + *Greška: Cijena mora biti veća od 0.*; control has `aria-invalid="true"` and `aria-describedby`.
- Textarea: min-height 8rem, with `.counter` below: *240 / 1000 znakova* (server-rendered max, JS updates live).

### Choice (checkbox / radio) — `.choice`
Native input, `accent-color: var(--tinta)`, 24 × 24 px, whole `label` is the tap target (min 44 px high). Label text right of the control.

### Price and distance inputs
Two `input type="number" min="0" step="10" inputmode="numeric"` side by side: *Cijena od* / *Cijena do* (`€ po mjesecu`). Distance: one `input type="number" min="0" step="0.5" inputmode="decimal"` *Udaljenost do faksa (km)* next to the faculty `select`. No sliders (not accessible without JS).

### Neighbourhood multi-select — `.tag-choices`
A `fieldset` with legend *Kvartovi*. Each neighbourhood is a `label.tag-choice` containing a visually hidden checkbox and the text. Checked = `.tag` look (tinta fill, papir text); unchecked = kartica with tinta border. On phone it lives inside the filters `<details>`.

### Filter panel — `.filters`
- Desktop (≥ 960): a kartica bar above the results, 2 px border, fields in a row (`display:grid; grid-template-columns: repeat(auto-fit, minmax(9rem, 1fr)); gap: var(--s-4)`), buttons *Primijeni* (primary) and *Spremi pretragu* (secondary) at the end; neighbourhoods on a second row.
- Phone: `<details class="filters">`; `<summary>` shows the active filters as text: *Filteri: FERIT, do 400 €, 2 sobe*; closed by default; inside, the same fields stacked and *Prikaži rezultate* at the bottom. Works with no JS.
- The form is a `GET` form, so the URL is the saved state.

### Listing card — `.lcard`
Anatomy (top to bottom): **price strip** (tinta fill, papir text, price 1.625rem 900 + `/ mj.`), **photo** (`aspect-ratio: 4/3`, `object-fit: cover`, height 110 px on phone/desktop in the grid), **facts row** (`<b>38</b> m²`, `<b>2</b> sobe`, `<b>9</b> min do FERIT-a`, numbers 1.2rem 800), **meta** (`.tag` neighbourhood + street, 0.875rem muted), optional `Režije uključene` label.
States: open (default), taken (`.badge--taken` over the price strip text, card has a dashed 2 px border), archived (not shown in search). Whole card is one link on the title (`<h3><a>`), the card has `:hover` underline on the title only.
Do: facts first, same order always. Don't: add a heart/favourite, ratings in the card, more than three facts.

### Key-tag label — `.tag`
Arrow-ended (see section 5). Tinta fill, papir text, `0.875rem`, padding `1px 18px 1px 10px`. `.tag--light`: papir fill, tinta text (on tinta bands). Used for neighbourhoods, section chips in a card, *provjeren stanodavac*. Not for buttons.

### Tenant note — `.note`
Dashed 2 px tinta border on papir (on kartica sections use the papir fill anyway), padding `16px 16px 16px 40px`, key ring at the left (14 px circle, 2 px border, vertically centered).
- `.note__quote`: Caveat 600 1.5rem, starts with „ and ends with “.
- `.note__meta`: Archivo 500 0.875rem: *bivša stanarka · 2024/25* + `.verif`.
- Anatomy order: quote, meta line, report link (*Prijavi recenziju*, `.btn--link`, 0.875rem).
- Deleted author: *Izbrisani korisnik · 2024/25*.
- Reserve an empty `.note__reply` slot below the meta (not displayed yet); landlord replies may come later.

### Verification label — `.verif`
Inline text with a small icon:
| Variant | Text | Look |
|---|---|---|
| `.verif--contract` | provjereno ugovorom | check icon, tinta, weight 700 |
| `.verif--residence` | provjereno prijavom boravišta | check icon, tinta, weight 700 |
| `.verif--none` | nije provjereno | no icon, `--tekst-prigusen`, weight 500 |
Unverified reviews come later in the list; the label is the only difference (no red).

### Rating display / input — `.rating`, `.rating-input`
- Display: `4,3 / 5` (Archivo 800) + five 14 px squares, filled `--tinta` for whole points, empty = 2 px tinta border. Text *4 od 5* in `aria-label` / visible text; never stars, never colour.
- Input: `fieldset` + legend *Ocjena*, five `radio` inputs styled as 44 × 44 px squares labelled `1` … `5`, with *1 = loše, 5 = odlično* hint. Checked = tinta fill, papir number. Radios are native, so no JS.

### Fair-rent block — `.fair`
Title *Je li cijena poštena?* (h3), then one of three states. Block: tinta fill, papir text on desktop and phone in the listing band; kartica fill + tinta border when used in a list or on the home explainer.
| State | Class | Content (example) |
|---|---|---|
| Estimate | `.fair--estimate` | Line 1 (fact): `380 € je 40 € iznad prosjeka za Sjenjak.` Above average → text `--upozorenje-svijetlo` (on tinta) or `--upozorenje` (on kartica), icon `triangle-alert`. At or below average → tinta text, icon `check`: `340 € je 20 € ispod prosjeka za Sjenjak.` Line 2: `Procjena: 300–330 €.` Line 3: `Pitaj zašto.` (only when above) |
| Range | `.fair--range` | `Procjena: 300–350 € za stan od 38 m² u Sjenjaku.` + a line `Tvoja cijena: 340 €.` (no red, no verdict) |
| Not enough data | `.fair--none` | `Još nema dovoljno podataka za Sjenjak.` + `Prikazat ćemo procjenu kad bude dovoljno oglasa.` No icon, muted text |
Always add the small line *Procjena nije ocjena stanodavca.* (0.875rem). Fairness to both sides: the block never calls a landlord names.

### Status badges — `.badge`
| Variant | Text | Look |
|---|---|---|
| `.badge--open` | Otvoren | kartica fill, 2 px tinta border, check icon |
| `.badge--taken` | Zauzet | tinta fill, papir text |
| `.badge--archived` | Arhiviran | dashed 2 px border, `--tekst-prigusen` text |
| `.badge--pending` | Čeka provjeru | dashed 2 px border, tinta text (landlord not verified) |
Height 28 px, padding `2px 10px`, 0.875rem 700. A badge always has a text, never colour only.

### Photo gallery — `.gallery`
Works without JS: a `ul` with `display:flex; overflow-x:auto; scroll-snap-type:x mandatory;` Each `li` is `flex: 0 0 100%` (phone) / `0 0 66%` (desktop), `scroll-snap-align:start`, image `aspect-ratio: 4/3; object-fit: cover`. Below: a row of thumbnails as links to `#foto-2` etc. (native anchor scroll), 64 × 48 px, 2 px border, current has a 4 px tinta bottom border. A caption *Fotografija 2 od 6*. Empty gallery: `.photo--empty`.
Alt text: describe the room (*Soba s krevetom i radnim stolom, prozor prema ulici*); if the landlord gave no text, use *Fotografija 2 od 6, Kapucinska 22*.

### Map and map pin — `.map`
- Library: Leaflet + OpenStreetMap (assumed). Frame: 2 px tinta border. Heights: strip 130 px (search, desktop), 150 px (listing, phone), 220 px (listing, desktop), landlord pin picker 320 px.
- Pins: see section 2. Attribution always visible (*© OpenStreetMap*).
- Without JS / failed tiles: `<noscript>` and `.map__fallback` show *Karta nije dostupna. Adresa: Kapucinska 22, Osijek.* The list stays complete.
- The map never carries information that is not in the list.

### Pagination — `.pager`
`nav aria-label="Stranice"` with `ul`. Items: *Prethodna*, `1 2 3 …`, *Sljedeća*. 44 × 44 px minimum, current page tinta fill + `aria-current="page"`. Links are real `?page=2` URLs.

### Tabs — `.tabs`
Links, not JS tabs. `nav` with `ul`; the current tab has a 4 px tinta bottom border and `aria-current="page"`. Used on Moderacija (*Recenzije*, *Prijave*, *Stanodavci*) and Moj račun (*Podaci*, *Račun*).

### Flash messages — `.flash`
Top of `<main>`, `role="status"` (success) or `role="alert"` (error). Kartica fill, 2 px border: `--uspjeh` (success, check icon) or `--upozorenje` (error, triangle icon, prefix *Greška:*). Text is a sentence with a fact: *Pretraga je spremljena. Javit ćemo ti na e-mail.* Closes only on next page load (no JS).

### Inline form errors and error summary
- `.field__error` as above.
- `.error-summary` at the top of the form: kartica, 2 px upozorenje border, `role="alert"`, `tabindex="-1"`; heading *Ispravi 2 polja:* and a list of links to the fields (`<a href="#cijena">Cijena mora biti veća od 0</a>`). The server renders both.

### Empty states — `.empty`
Dashed 2 px tinta border on papir, heading with a fact, one sentence, one action.
Example: *Nema stanova do 250 € u Sjenjaku.* / *Najjeftiniji ovdje je 290 €. Makni jedan filter ili spremi pretragu pa ti javimo kad se pojavi.* / `[Makni filtere]` `[Spremi pretragu]`.

### Confirmation (works without JS) — `.confirm`
A separate page (T4) shown after the action link: kartica panel, h1 *Arhivirati oglas?*, consequence in one fact (*Oglas više neće biti vidljiv u pretrazi. Recenzije stana ostaju.*), buttons `[Arhiviraj oglas]` (danger) and `[Odustani]` (secondary), as a `POST` form. Optional enhancement later: `<dialog>`.

### Header / nav — `.site-header`
Tinta band; left logo (main version); right nav, papir text, weight 600, active item underlined 3 px papir. Logged-out/in/role variants:
| Role | Nav (desktop) | Right |
|---|---|---|
| Logged out | Pretraga · O projektu | `Prijava` (secondary-on-dark button) |
| Student | Pretraga · Javi mi · Moj račun | `Odjava` |
| Landlord | Moji stanovi · Objavi stan · Moj račun | `Odjava` |
| Moderator | Moderacija · Pretraga | `Odjava` |
Phone: logo left, `Izbornik` button right (`<details class="nav-menu">` with icon `menu` + text); open panel = tinta full width, each link 44 px high with a papir 1 px divider (the only 1 px line allowed, as a separator on dark). Logout is a `POST` form with a button styled as `.btn--link`.

### Footer — `.site-footer`
Papir fill, 2 px tinta top border. Links *O projektu*, *Pravila privatnosti*; line *Stanopis · Osijek*. No social icons.

---

## 8. Page by page

Common to every page: header, flash area, `<main id="main">` with a *Preskoči na sadržaj* link before the header, footer. All forms are plain `POST` forms with server-side errors.

**1. Početna** (T1). Purpose: say what Stanopis is in one look, get to the search. Layout: tinta band with h1 *Stanovi u Osijeku, s riječima bivših stanara.* (the accent phrase *bivših stanara* in mjed, the one accent), under it the quick search `.filters`-style kartica (faks, cijena do, sobe, *Traži stan*). Then *Najnoviji oglasi* (3 `.lcard`; phone 1 column), then two explainers: *Stari stanar* with a sample `.note`, and *Je li cijena poštena?* with a `.fair` block. Phone: stacked. States: no listings → `.empty` (*Još nema oglasa. Objavi stan ako si stanodavac.*). Main action: *Traži stan*.

**2. Pretraga** (T2). Purpose: find a flat. Layout desktop: `.filters` bar, `.map` strip 130 px, header row (*34 stanova* + sort `select` + *Primijeni*), 2-column `.lcard` grid, `.pager`. Phone: `<details>` filters, buttons row (*Karta* link to the map section, *Spremi pretragu*), 1-column cards. *Karta* on phone is an anchor to `#karta` (a taller 260 px map below the list) or the strip at top; it must not hide the list. States: empty (`.empty`), logged out (*Spremi pretragu* leads to *Prijava*), error in filters (error summary above the bar). Main action: *Primijeni*. Sorting: *najnovije, cijena rastuće, cijena padajuće, najbliže faksu*.

**3. Oglas** (T3). Purpose: decide to contact the landlord. Order is fixed: dark band (badge, h1 *Stan od 38 m², Sjenjak*, price `380 € po mjesecu`, *Režije uključene* label, **fair block** next to it; phone: stacked), then gallery, facts card (m², sobe, kat, parking, `.tag` kvart, street), distances card (*9 min pješice do FERIT-a*, up to 3 faculties; one chosen faculty from search first), map, **Stari stanar** (summary `4,3 / 5 · 7 recenzija`, 3 notes, *Prikaži sve recenzije*, *Napiši recenziju*, *Prijavi recenziju* per note), previous listings of the same flat (*2025/26: 350 €*), landlord block (name, `.tag` *provjeren stanodavac* or `.badge--pending`, contact area **reserved**: dashed box until the team decides). Phone: sticky bottom bar with price + `Kontakt` button (`position:sticky; bottom:0; border-top: var(--border)`). States: **taken** (badge *Zauzet*, bar replaced by *Ovaj stan je iznajmljen. Pogledaj slične oglase.* link), **archived** (badge *Arhiviran*, reviews stay). Logged out: *Napiši recenziju* leads to *Prijava*. Main action: *Kontakt* (reserved).

**4. Profil stanodavca** (T3). Purpose: see the landlord's flats and reviews. Layout: band with name, `.tag` *provjeren stanodavac* or `.badge--pending`, average rating over all flats; then per flat a block: address, `.badge` of the current listing, average rating, 2 notes, *Svi stanovi i recenzije*. Archived flats shown with `.badge--archived`. Phone: stacked. Empty: *Stanodavac još nema stanova.* No contact details unless decided.

**5. Napiši recenziju** (T4). Layout: h1 *Napiši recenziju za Kapucinska 22*; `.rating-input`; textarea with counter (max 1000); a kartica block *Kako provjeravamo*: *Poslat ćemo ti e-mail s molbom za dokaz da si stanovao/la ovdje: ugovor o najmu ili potvrdu o prijavi boravišta. Dok ga ne pošalješ, recenzija je označena kao nije provjereno.*; button *Objavi recenziju*. Success page: *Recenzija je objavljena. Provjeri e-mail: tamo piše što poslati.* States: errors (summary + inline), already reviewed (*Već si napisao/la recenziju za ovaj stan.* + link *Uredi*).

**6. Prijavi recenziju** (T4). Layout: the reported note shown read-only, `textarea` *Zašto je prijavljuješ?* (required, counter), button *Pošalji prijavu* (primary), *Odustani*. Success: flash *Prijava je poslana. Moderator je pregledava.* Error: summary.

**7. Javi mi / Spremljene pretrage** (T6). Layout: h1 *Javi mi*; list of `.saved` cards: filters as text (*FERIT · do 400 € · 2 sobe · Sjenjak, Tvrđa*), how many open listings match now (*12 oglasa trenutno*), `.choice` *Javi mi e-mailom* (checkbox, a small `POST` form *Spremi*), actions *Pogledaj rezultate*, *Obriši* (danger link with confirm page). Empty: *Nemaš spremljenih pretraga.* + link *Traži stan*.

**8. Moj račun** (T4 with `.tabs`). *Podaci*: name, faculty from AAI@EduHr (read-only, hint *Podatke uzimamo iz AAI@EduHr*). *Račun*: section *Izbriši račun* with the consequence in a kartica panel: *Tvoje recenzije ostaju kao „Izbrisani korisnik“. Spremljene pretrage se brišu.* → `.btn--danger` *Izbriši račun* → confirm page (T4). Landlords see name, e-mail, phone, verification status (*Čeka provjeru* / *Provjeren*).

**9. Prijava** (T4, wide narrow). Two stacked kartica panels with 2 px borders: *Student* (text *Prijavi se svojim AAI@EduHr računom.* + primary `.btn` *Prijavi se putem AAI@EduHr*) and *Stanodavac* (*Unesite e-mail, poslat ćemo Vam kod.* + email field + `.btn--secondary` *Pošalji kod*; link *Registracija stanodavca*). On desktop the two panels sit side by side (`1fr 1fr`). Error: invalid e-mail format via inline error.

**10. Registracija stanodavca** (T4, *Vi*). Fields: e-mail, ime, prezime, telefon, each with hint. Intro: *Nakon registracije moderator provjerava Vaš račun. Oglase možete pripremiti odmah.* Button *Registriraj se*. Errors inline + summary.

**11. Unesi kod** (T4). Text: *Ako račun postoji, poslali smo kod.* (always the same) *Kod vrijedi 5 minuta.* *Provjerite i neželjenu poštu.* (to landlords: *Vi*). One field `inputmode="numeric" autocomplete="one-time-code" maxlength="6"`, big (1.75rem, letter-spacing 0.3em, `tabular-nums`). Counter text *Preostali pokušaji: 3* after a wrong try (*2*). Links: `.btn--link` *Pošalji novi kod*. After 3 failures: *Kod je istekao. Zatražite novi.* Buttons: *Prijavi se*.

**12. AAI@EduHr greška** (T5). h1 states what happened: *Prijava nije uspjela.* Reason variants: *Prijavu si otkazao/la.* / *Ovaj račun nije studentski.* / *AAI@EduHr trenutno ne odgovara.* Then: what to do (*Pokušaj ponovno*, *Stanodavac si? Prijavi se e-mailom.*). Buttons *Pokušaj ponovno* (primary), *Natrag na početnu*.

**13. Moji stanovi** (T6, *Vi*). Layout: h1 *Moji stanovi*; if not verified: kartica panel with `.badge--pending` *Vaš račun čeka provjeru. Oglase možete pripremiti, objavit će se nakon provjere.* For each flat: a block with address, m², sobe; below its listings as rows: price, `.badge`, date, actions *Uredi*, *Označi kao zauzet*, *Arhiviraj*, and per flat *Novi oglas za ovaj stan*. Archived flats in a collapsed `<details>` *Arhivirani stanovi (2)*. Main action: *Objavi stan* (primary) in the header area. Empty: *Još nemate stanova. Objavite prvi.* + `.btn`.

**14. Objavi stan** (T4, two steps). Step indicator text *Korak 1 od 2: Stan* (and *Korak 2 od 2: Oglas*); not clickable, no JS. **Step 1 (Stan)**: street, house number, floor (optional), unit (optional), m², rooms, parking type (select), neighbourhood (select), **pin on map** (map 320 px with the hint *Kliknite na kartu ili upišite adresu*; fallback fields *Geografska širina/dužina* readonly hidden → without JS, the server geocodes the address and shows the result on the next page with *Je li ovo ispravno?*). Pin outside Osijek → error *Pin mora biti unutar Osijeka.* Button *Nastavi na oglas*. **Step 2 (Oglas)**: price (€ po mjesecu, rent only), `.choice` *Režije su uključene u cijenu*, description with counter (max 1000), photo upload (`input type=file multiple accept="image/*"`; preview list is the JS enhancement; hint *Prva fotografija je naslovna.*; the size limit is **undecided**, put `data-max` placeholder). Button *Objavi oglas*. A landlord with an existing flat goes straight to step 2 (*Novi oglas za Kapucinska 22*). Errors: summary + inline.

**15. Uredi oglas** (T4). The step 2 form pre-filled; under it a kartica section *Status*: *Označi kao zauzet* (secondary) and *Arhiviraj oglas* (danger), each leads to a **confirm page**. Success flash *Oglas je spremljen.*

**16. Moderacija** (T6 with `.tabs`: *Recenzije (4)*, *Prijave (2)*, *Stanodavci (1)*). Desktop-first table (`<table>`, header row tinta, rows kartica, 2 px borders; phone: each row becomes a stacked block). *Recenzije*: author, flat, rating, text excerpt, label, actions *Provjereno ugovorom*, *Provjereno prijavom*, *Sakrij*, *Obriši*. *Prijave*: reason, the reported note, actions *Sakrij recenziju*, *Odbij prijavu*. *Stanodavci*: name, e-mail, telefon, *Provjeri*. Hidden reviews: tab filter *Skrivene* with *Vrati*. Each destructive action has a confirm page. Empty: *Nema stavki na čekanju.*

**17. O projektu, Pravila privatnosti, 404, 500** (T5). *O projektu*: h1, 4–5 short paragraphs, who we are (student team), what we protect (students) and that we are fair to landlords; no invented numbers. *Pravila privatnosti*: long text, h2 per section, 68ch, table of contents links on desktop. **404**: h1 *Ove stranice nema.* + one sentence with a fact (*Adresa se možda promijenila.*) + `[Natrag na početnu]` `[Traži stan]`. **500**: h1 *Nešto je pošlo po zlu na našoj strani.* + *Pokušaj ponovno za nekoliko minuta.* + same buttons. Both use the light logo, no header nav.

**18. E-mailovi** (note for the teammate). Papir `#ece6d6` background, a kartica block 560 px wide with a 2 px tinta border, light logo (tinta mark + tinta wordmark) on top, text Archivo (fallback Arial), body 16 px, **code** in 28 px bold with `letter-spacing: 0.3em`. Login code mail: *Vaš kod je 482 913. Vrijedi 5 minuta.* Alert mail: h1 *3 nova oglasa za tvoju pretragu*, then per listing a row (price, m², minutes, `.tag`-like text) and one button *Pogledaj oglase*. Inline styles, no web fonts needed, no images except the logo.

---

## 9. Text in the UI

### Voice rules
- Short sentences. A fact in every line (a price, minutes, m², a year).
- Students: *ti*. Landlords: *Vi* (capital V), no slang. Moderators: *ti*.
- Fair to both sides: *Pitaj zašto*, not *Gazda te vara*.
- No slogans, no exclamation marks, no English housing words. Use *stan, soba, stanar, bivši stanar, stanodavac, najam / stanarina, režije, kaucija, kvart, faks*.
- Buttons: verb + object (*Spremi pretragu*, *Objavi stan*, *Napiši recenziju*). The same action has the same name everywhere.

### Error message pattern
*What is wrong + what to do*, specific to the field, no apology, no blame: *Cijena mora biti veća od 0.* / *Upiši broj, na primjer 380.* / *Pin mora biti unutar Osijeka.* Prefix visible: *Greška:*. Form-level: *Ispravi 2 polja:*.

### Standard strings
| Context | Text |
|---|---|
| Nav | Pretraga · Javi mi · Moj račun · Moji stanovi · Objavi stan · Moderacija · O projektu · Prijava · Odjava · Izbornik |
| Buttons | Traži stan · Primijeni · Spremi pretragu · Objavi stan · Objavi oglas · Napiši recenziju · Objavi recenziju · Pošalji prijavu · Prijavi se · Prijavi se putem AAI@EduHr · Pošalji kod · Pošalji novi kod · Uredi · Označi kao zauzet · Arhiviraj oglas · Izbriši račun · Odustani · Nastavi na oglas · Provjeri · Sakrij · Vrati · Obriši |
| Labels | Faks · Cijena od / do (€ po mjesecu) · Sobe · Udaljenost do faksa (km) · Kvartovi · Ocjena · Tekst recenzije · Ulica · Kućni broj · Kat · Stan br. · Parking · Kvart · Opis · Fotografije · E-mail · Ime · Prezime · Telefon |
| Status | Otvoren · Zauzet · Arhiviran · Čeka provjeru · provjeren stanodavac |
| Labels on price | Režije uključene · Režije nisu u cijeni. Pitaj koliko su bile u siječnju. |
| Verification | provjereno ugovorom · provjereno prijavom boravišta · nije provjereno · Izbrisani korisnik |
| Success | Pretraga je spremljena. · Oglas je spremljen. · Recenzija je objavljena. · Prijava je poslana. |
| Errors | Cijena mora biti veća od 0. · Upiši e-mail u obliku ime@primjer.hr. · Opis može imati najviše 1000 znakova. · Kod nije točan. Preostali pokušaji: 2. · Kod je istekao. Zatražite novi. · Pin mora biti unutar Osijeka. |
| Empty | Nema stanova do 250 € u Sjenjaku. · Nemaš spremljenih pretraga. · Nema stavki na čekanju. · Još nemate stanova. |
| Login | Ako račun postoji, poslali smo kod. · Kod vrijedi 5 minuta. · Provjerite i neželjenu poštu. |

---

## 10. Accessibility (WCAG 2.2 AA)

- Contrast: section 2. Text ≥ 4.5:1, large text and UI shapes ≥ 3:1. Colour is never the only signal.
- **Focus**: visible `3px` outline on every interactive element (`:focus-visible`), never `outline: none`. Focus is never hidden under the sticky bottom bar (`scroll-padding-bottom: 5rem`).
- **Tap targets**: at least 44 × 44 px (`min-height: 44px; min-width: 44px`) for buttons, inputs, links in lists, pager, tag choices.
- **Keyboard**: tab order = visual order. Filters are a normal form (`Enter` submits). `<details>` opens with `Enter`/`Space`. Map: Leaflet keyboard on (arrows pan, `+`/`-` zoom); every pin has a list counterpart with a link, so the map is optional. The pin picker has the address field as the keyboard route.
- **Skip link**: *Preskoči na sadržaj* as the first focusable element.
- **Labels**: every control has a visible `<label for>`; groups use `fieldset` + `legend`; hints via `aria-describedby`.
- **Errors**: error summary `role="alert"` (focus it on load); `aria-invalid="true"` + `aria-describedby` on invalid fields; flash `role="status"`/`"alert"`.
- **Headings**: one `h1` per page, no skipped levels.
- **Alt text**: informative photos: describe the room; decorative shapes `alt=""`; icons `aria-hidden="true"`; map `role="img"` with `aria-label`.
- **Language**: `<html lang="hr">`; `lang="en"` on English words (rare).
- **Motion**: `prefers-reduced-motion` respected (section 5). No auto-playing anything.
- **Zoom**: works at 200 % zoom and 320 px width without horizontal scroll (tables scroll in their own `overflow-x:auto` wrapper).
- **Target size, dragging**: no drag-only interactions (rating and sorting are buttons/radios).

---

## 11. Implementation notes for plain CSS

### Tokens (`base.css`, top)
```css
:root {
  /* brand */
  --tinta: #1f2a44;  --papir: #ece6d6;  --kartica: #fbfaf6;
  --mjed: #b8892b;   --upozorenje: #b23a2a;
  /* derived */
  --tinta-hover: #2e3d63;
  --tekst-prigusen: #55607a;
  --tekst-prigusen-na-tinti: #cfc9b8;
  --upozorenje-svijetlo: #ff9d8f;
  --uspjeh: #2f6b3f;
  --ploha: #d8d0b8;
  --rijeka: #a9b4c6;
  --onemogucen-bg: #dcd6c5;
  --onemogucen-tekst: #6b7388;
  /* type */
  --font-text: "Archivo", system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
  --font-hand: "Caveat", "Segoe Print", cursive;
  --fs-h1: 1.75rem; --fs-h2: 1.375rem; --fs-h3: 1.2rem;
  --fs-body: 1rem; --fs-small: 0.875rem; --fs-quote: 1.5rem;
  --fs-price: 1.875rem; --fs-price-card: 1.625rem;
  /* spacing */
  --s-1: 0.25rem; --s-2: 0.5rem; --s-3: 0.75rem; --s-4: 1rem;
  --s-5: 1.5rem;  --s-6: 2rem;   --s-7: 3rem;    --s-8: 4rem;
  /* shape */
  --border: 2px solid var(--tinta);
  --border-dashed: 2px dashed var(--tinta);
  --tap: 44px;
  --container: 1216px;
}
@media (min-width: 960px) { :root { --fs-h1: 2.5rem; --fs-h2: 1.625rem; --fs-price: 2.375rem; } }
html { font-size: 106.25%; }
```

### Naming and files
- BEM-lite classes: `.lcard`, `.lcard__price`, `.lcard--taken`. States as classes only when the server decides them (`.is-open` for `<details>` is not needed: use `[open]`).
- Layout helpers (few): `.container`, `.container--narrow`, `.stack` (vertical gap), `.cluster` (wrapping row), `.visually-hidden`.
- **`base.css`**: tokens, reset, typography, layout helpers, **all components in section 7**, header, footer, flash, forms.
- **Per-page CSS** (`home.css`, `search.css`, `listing.css`, `landlord-dashboard.css`, `moderation.css`, …): only the page's grid/placement (how many columns, where the map goes). If two pages need the same thing, move it to `base.css`.
- Load order in `base.html`: Google Fonts link, `base.css`, then `{% block page_css %}`.

### JavaScript or not
| Feature | Without JS (must work) | JS enhancement |
|---|---|---|
| Search and filters | `GET` form, pager links | none needed |
| Phone filters / menu | `<details>` | none |
| Gallery | scroll-snap + `#foto-n` anchors | none |
| Map | list is complete; fallback address text | Leaflet map, pins, hover highlights pin |
| Pin on landlord form | address fields → server geocodes → *Je li ovo ispravno?* | click-to-pin |
| Photo upload | plain file input | preview thumbnails |
| Character counter | server shows max | live count |
| Confirm dialogs | separate confirm page | optional `<dialog>` later |
| Rating, neighbourhoods, tabs, pagination | native radio/checkbox/links | none |

---

## 12. Done when the design is right (checklist for any new page)

- [ ] Extends `base.html`; `lang="hr"`; one `h1`; skip link works.
- [ ] Works with JavaScript turned off (forms, links, `<details>`).
- [ ] Uses only tokens from `base.css`; no new hex value, no inline colours.
- [ ] No gradient, shadow, rounded corner (except the key ring), emoji, stock photo.
- [ ] Caveat appears only inside `.note__quote`; mjed is text only on tinta; red only for attention.
- [ ] At most one mjed accent in the view; at most one primary `.btn`.
- [ ] Every line has a fact where a fact exists; no slogans; no English housing words.
- [ ] *Ti* / *Vi* correct for the audience.
- [ ] Prices `380 €` (nbsp), tabular figures; per month, rent only.
- [ ] Buttons say what happens.
- [ ] Every control has a visible label; errors: summary + inline, with *Greška:* and icon.
- [ ] Tap targets ≥ 44 px; focus visible; tab order logical.
- [ ] Looks right at 320, 390, 640, 960, 1280 px; no horizontal scroll at 320 px (tables in own scroll wrapper).
- [ ] Empty, error and logged-out states exist and have a next action.
- [ ] Icons only with text; `aria-hidden="true"` on the SVG.
- [ ] Contrast checked for any new colour pair and added to section 2 (if a new pair is needed).
- [ ] Sample data in mockups marked *primjer*.
