# NOREL — Image manifest (after final image integration)

All photographs are the supplied Gemini renders; none were generated, replaced or altered in this audit. Every `<img>` has real
`width`/`height` matching the file, `object-fit: cover`, descriptive `alt`, `decoding="async"`, and `loading="lazy"` except the
above-the-fold heroes (eager; home hero also `fetchpriority="high"`). Paths and filenames are unchanged.

| Page | Image | Placement |
|---|---|---|
| Home | hero/home-hero · home/philosophy · home/service-kitchen · service-bathroom · service-whole-home | hero, philosophy, 3 services |
| Home | home/card-alder · card-stillwater · card-oakline · card-slow | Selected Projects (4) |
| Home | home/compare-before · compare-after | before/after slider (intentional pair) |
| Home | home/contact-band | CTA background (decorative, `alt=""`) |
| Work | hero/work-hero | hero |
| Work | projects/<alder·stillwater·oakline·slow·luma·solace·sunday·haven>-before / -after | 8 independent sliders (intentional pairs) |
| Work | details/haven-bedside · evening-living-a · evening-living-b · slow-armchair · solace-mirror · luma-shelving · luma-millwork | detail gallery (6) + millwork study |
| Services | services/kitchen · bathroom · whole-home · material-direction | 3 services + material direction |
| Approach | approach/stage-01-discover · stage-02-material-board · stage-03-transform · stage-04-reveal · principles | 4 stages + principles |
| Alder House | projects/alder-detail-main · island · cabinetry · lighting | gallery (main + 3 views; thumbnails reuse the same 4 files by design) |
| Alder House | projects/alder-detail-stone | materials section |

## Audit result (153 image renders at 1440 / 768 / 390)
No broken or missing files · no distortion · no stale dimension attributes · no missing alt · no above-the-fold lazy images ·
no exact duplicates and no image reused across pages (excluding intentional before/after pairs and Alder thumbnails).

## Needs manual attention
1. `projects/alder-detail-main.webp` is the **same photograph** as `projects/alder-after.webp` (re-encoded; pixel difference ≈1.5%).
   The case-study hero therefore repeats the Work-page "after" image. Please render a different Alder view for this file.
2. The Alder gallery's 4 views (main / island / lighting) are three near-identical angles of one island. A different room angle
   (e.g. a wider shot, or the hood/stool detail) would give the switcher more variety.
3. `details/slow-armchair` and `home/card-slow` show the same Slow House living room from similar angles.
4. `details/evening-living-a/b` come from the files named `refernce_1/refrence_2`; confirm they are your own renders.
5. Weight: the new files are 450–880 KB each (~19 MB total). They are lazy-loaded, but re-exporting at WebP quality ~75–80 would
   cut payload by roughly half without visible loss (`services/material-direction` 880 KB, `home/card-slow` 724 KB are the heaviest).
6. Full-bleed backgrounds (home hero, contact band) crop heavily on phones by nature; they were checked visually and read well.
