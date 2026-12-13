# NOREL — Implementation report (v3: sizing refinement + image audit)

## 1. Sizing / proportion refinement (cause → fix)
**Causes of the "zoomed-in" feel:** content width 1456px; hero up to 880px tall; H1 up to 72px, section headings 56px, card titles 32px;
17–18px body copy; 96–128px section/CTA padding; 24–48px fixed gutters; oversized image frames (e.g. a 780×860 lead card, 720×800 stage photos).

**Fixes (no scaling hacks, no `!important`):**
- Fluid tokens in `main.css :root`: `--maxw 1240px`, `--page-margin clamp(20px,4vw,40px)`, `--gap clamp(16px,2.1vw,28px)`,
  `--space-section` (104 → 88 → 76 → 56 across breakpoints), `--measure`, and a type scale `--fs-hero/h2/h3/h4/card/body/small/label`.
- Type: hero 36→68px, section headings 28→46px, card titles 20→26px, body 16px, labels 11–12px; nav/buttons/CTA tightened.
- Heroes 82svh/≤740px desktop, 72svh phone; CTA padding 64–96px; project cards re-proportioned (lead card 6/12 cols, 4:4.6).
- Responsive rewritten: tablet keeps the editorial two-column rhythm (philosophy, home services, project pairs); phones go single-column with
  frame ratios matched to each photo's orientation; 320px safeguards; compact 60px mobile header; unchanged menu behaviour.
- Inline sizing styles moved to CSS classes. Animations, sliders, filters, carousel untouched (reduced-motion still respected).

## 2. Image integration audit — problems found and corrections
| Problem | Correction |
|---|---|
| 24 replaced photos had different dimensions; `width`/`height` attributes were stale (e.g. 672×725 for a 1024×1024 file) | Pages regenerated; every attribute now reads the real file size (0 mismatches) |
| `alt` text still described the OLD images (e.g. Stage 03 "completed green kitchen" is now a kitchen under construction; Stillwater/Services bath, Oakline, Approach principles, 2 gallery captions) | Rewrote 18 alt texts + 3 gallery captions + 2 Alder captions to match the new photos |
| Portrait photos forced into landscape frames on tablet/phone (crops of 40–50%: philosophy, kitchen, bathroom, Alder card, work hero, material board, millwork) | Frames re-composed per orientation; audit now shows 0 heavy crops except the two full-bleed backgrounds |
| Home kitchen portrait inside a landscape desktop frame (48% crop) | Row recomposed as a portrait frame |
| Rule-order bug made the phone material board crop 50% | Fixed |
| Inline styles on image frames blocked responsive sizing | Replaced by `.frame--tall/--square/--inset` |
| Obsolete `_source/images.py` would have overwritten your new photos if re-run | Deleted |

Checked: file existence, orientation match, no exact duplicates, no cross-page reuse (excluding intentional before/after pairs and Alder thumbnails), lazy-loading
(only heroes eager), `object-fit: cover` everywhere, no distortion. See IMAGE-MANIFEST.md for the placement table.

## 3. Tests actually run (Playwright / Chromium, local server)
- 5 pages × 8 widths (1440, 1280, 1024, 768, 430, 390, 375, 320): no horizontal overflow, no console errors, no failed requests.
- Image audit across 153 renders at 1440/768/390 (see above).
- Functional suite (85 checks): links/anchors, 8 independent sliders (mouse/keyboard/touch), filters, deep links, carousel, FAQ, mobile menu (Escape, focus restore,
  scroll lock, navigation), Alder gallery. 81 pass; the 4 non-passes are test-harness artifacts I verified individually (intentional Alder main/thumbnail duplicate,
  two sliders already moved by an earlier assertion, smooth-scroll timing).
- Visual review of screenshots at desktop, tablet and phone on all pages.

## 4. Not tested / remaining
Real devices, Safari/Firefox, screen readers, Lighthouse. Items needing manual attention are listed in IMAGE-MANIFEST.md (notably: Alder main = same photo as Work "after").
