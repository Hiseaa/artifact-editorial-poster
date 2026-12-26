---
name: artifact-editorial-poster
description: Transform museum and heritage-object photographs into fact-checked, context-responsive editorial posters by identifying or confirming the object, researching authoritative records, conservatively improving the photograph, deriving culture- and period-appropriate backgrounds, graphics, boundary transitions, and title emblems from object-specific evidence, and typesetting verified Chinese, English, or bilingual information accurately. Use when a user supplies a museum, exhibition, archaeological object, artwork, sculpture, vessel, textile, manuscript, or other heritage-object photo or name and wants identification, research, faithful photo enhancement, a museum-catalog or zine-style poster, or an artifact information layout.
---

# Artifact Editorial Poster / 器物纸志

Version 1.0

Create a researched museum-editorial poster in which the artifact photograph remains evidence, the graphic language comes from the artifact, and every factual line is traceable. Treat image restoration, historical research, visual design, and typesetting as separate quality surfaces. The English product name is **Artifact Editorial Poster**; the Chinese product name is **器物纸志**.

## Non-Negotiable Principles

1. Preserve the artifact's shape, material, decoration, inscription, damage, patina, and restoration evidence.
2. Distinguish confirmed identity, probable identification, and unknown identity. Never convert visual resemblance into certainty.
3. Prefer authoritative museum and heritage sources. Mark scholarly interpretation and disagreement as such.
4. Let the artifact determine the poster's visual language. Derive background color, line quality, decoration, boundary treatment, and title emblem from the artifact's own form, material, ornament, cultural context, and historical period.
5. Use broad cultural categories only to narrow candidate visual languages; never substitute generic Chinese, Western, ancient, or museum styling for object-specific evidence.
6. Generate the visual plate without long factual text, then typeset verified copy deterministically with a real font.
7. Keep the result flat, tactile, editorial, and non-commercial. Avoid souvenir, auction, luxury-product, and generic cultural styling.
8. Never fabricate missing ornament, inscriptions, dimensions, provenance, inventory numbers, seals, logos, or official-looking marks.
9. Keep identification mechanics off the poster surface. Never print labels such as `identification basis`, `recognition evidence`, `confidence`, `search result`, or diagnostic notes. Keep them in the internal workflow; express material uncertainty only through qualified object wording when it affects public-facing facts.
10. Do not add page numbers, folios, issue numbers, plate numbers, or decorative numeric counters unless the user requests them or the deliverable is genuinely multi-page and requires navigation.
11. When identity and external research are sufficiently supported, include at least one verified numeric artifact fact in the poster copy, and prefer two when space allows. Prioritize date or date range, dimensions, weight, production year, excavation year, or another meaningful measured or cataloged value. Never invent a number to satisfy layout.
12. Use a verified English object title or a conservative English class term as optional editorial microtype when it enriches hierarchy. Preserve the holding institution's English title when available; do not manufacture pseudo-scholarly translations.

## Read References Selectively

- Read [identification-and-sources.md](references/identification-and-sources.md) whenever identity is not already supported by a unique official record, or whenever research is requested.
- Read [artifact-photo-restoration.md](references/artifact-photo-restoration.md) before enhancing, isolating, relighting, or regenerating any supplied artifact photograph.
- Read [contextual-art-direction.md](references/contextual-art-direction.md) before choosing cultural form language, background color, artifact-to-background transition, or the title emblem.
- Read [editorial-design-system.md](references/editorial-design-system.md) before composing or generating the poster plate.
- Read [typography-and-copy.md](references/typography-and-copy.md) before writing, translating, shortening, or placing museum copy.
- Read [quality-gates.md](references/quality-gates.md) before returning any completed poster.

## Workflow

### 1. Inspect the Input

Determine whether the user supplied:

- a photograph and a name;
- a photograph with a label or inventory number;
- an unlabeled photograph;
- a name without a photograph; or
- several views of one or more objects.

Inspect every supplied image before planning. Separate artifact views from label views. For multiple artifact views, choose one hero view and use the others as evidence for inscriptions, underside, reverse, construction, and detail.

Do not ask for information that can be recovered safely from a visible label, filename, supplied context, or authoritative search. Ask only when uncertainty would materially change the identity, historical copy, or design.

### 2. Establish Identity

Build an internal Identification Card:

- object class and likely material;
- form, proportions, construction, ornament, inscription, marks, damage, and mount;
- visible label, museum, location, and inventory clues;
- one to three candidates;
- evidence for and against each candidate;
- confidence: high, medium, or low.

Use a user-supplied name as a query, not unquestioned proof. Prefer label OCR, museum name, accession number, and unique inscription over generic visual similarity.

Proceed rules:

- **High confidence:** proceed with the confirmed identity.
- **Medium confidence:** use qualified wording such as `probably`, `possibly`, or `attributed to`; expose the uncertainty in the result.
- **Low confidence:** identify only the defensible class or period. Request a label, museum, location, or name when a specific identity is required.
- **Competing candidates:** pause for confirmation when the choice changes the title, date, provenance, or interpretation. Otherwise continue with conservative copy.

Never upload the source photograph to an unrelated reverse-image-search service without explicit consent. Prefer visible-label OCR and text-based research.

### 3. Research and Build an Evidence Ledger

Follow [identification-and-sources.md](references/identification-and-sources.md). Record each proposed poster fact with:

- field;
- normalized value;
- source;
- source tier;
- confidence;
- whether it is fact, interpretation, attribution, or dispute.

Keep conflicts visible. Never merge incompatible sources into a synthetic claim. If browsing is unavailable, state the limitation and do not imply external verification.

Build an Editorial Record containing only supported fields:

- preferred title and optional verified translated title;
- date or cultural period;
- material and technique;
- dimensions;
- findspot or provenance;
- holding institution and accession number;
- 50–120 Chinese characters or roughly 35–90 English words of body copy;
- one to three observation points;
- source list and uncertainty note.

Add a **Numeric Fact Check**:

- collect verified date, dimensions, weight, count, or other quantitative metadata from the ledger;
- select at least one artifact-relevant numeric fact for the poster when identification and research succeeded;
- prefer two facts of different kinds, such as date plus dimensions, when both are authoritative and legible;
- treat accession numbers and the poster version as identifiers, not substitutes for meaningful artifact facts;
- if no reliable quantitative fact exists, omit it and note the limitation in the accompanying response rather than fabricating one.

Omit unsupported fields rather than filling space.

### 4. Diagnose and Enhance the Photograph

Build a Photo Condition Card:

- exposure and clipped highlights;
- shadow readability;
- white balance and display-light color cast;
- glass glare, reflections, haze, and case edges;
- noise, blur, compression, perspective, and lens distortion;
- background distractions;
- recoverable and unrecoverable regions;
- whether isolation is safe.

Follow [artifact-photo-restoration.md](references/artifact-photo-restoration.md). Correct observation conditions, not history. Do not reconstruct invisible decoration or erase historically meaningful wear. If a critical region is irrecoverable, disclose it and design around it.

When using image generation to enhance the photograph, use the supplied image as the reference and state exact invariants: silhouette, proportions, decoration, inscription, material color, patina, damage, and orientation. Prefer conventional image adjustment for exposure and color when available; use generative editing only when it can preserve evidence reliably.

### 5. Distill the Artifact's Visual Language

Build an Artifact Visual Card:

- semantic nucleus;
- defining silhouette and center of gravity;
- one to three diagnostic details;
- ornament unit, rhythm, symmetry, and negative shapes;
- inscription or mark behavior;
- material texture and edge condition;
- native palette and one candidate structural hue;
- forms suitable for a field, contour, crop, underprint, or paper boundary;
- sacred, funerary, or culturally sensitive signs that must not become casual decoration.

Every supporting graphic must derive from a documented or visible artifact feature. Remove any element whose only purpose is to make the poster look "designed."

### 6. Build the Contextual Art Direction

Follow [contextual-art-direction.md](references/contextual-art-direction.md). Build:

- a **Contextual Art Direction Card** covering culture, region, period, object class, material, technique, function, and protected cultural signs;
- a **Background Color Decision** derived from the artifact palette, material, value structure, and text contrast rather than a fixed paper color;
- a **Boundary Transition Decision** with one primary transition, one to three pressure points, protected evidence, and unaffected natural contour;
- a **Title Emblem Card** that reduces one diagnostic contour or detail into a simple source-faithful line drawing beside the object title.

Apply this evidence order: the object itself, other reliable views of the same object, closely matched period/region/object-class material, then neutral editorial design. Reject any cultural ornament that cannot be traced to one of these levels.

### 7. Select One Poster Mode

Use one primary mode from [editorial-design-system.md](references/editorial-design-system.md):

- **Collection Plate:** evidence-led, quiet, and information-forward.
- **Paper Collage / Editorial Material Collage:** truthful photographic anchor expanded by artifact-derived illustration, context-responsive background, boundary transition, and print structure. Use by default.
- **Detail Study:** magnify ornament, inscription, construction, or material evidence.

Default to a vertical 3:5 canvas unless the user requests another ratio or the source orientation strongly favors landscape. Preserve a clear artifact anchor, information zone, artifact-derived graphic field, reading path, and active negative space.

### 8. Generate the Visual Plate

Compile only pixel-visible instructions in seven compact sections:

1. cultural and object context with the exact evidence behind the visual language;
2. canvas, background color field, quiet-space share, artifact position, hierarchy, and eye path;
3. truthful photographic region, permitted corrections, and protected invariants;
4. artifact-derived field, retain/merge/omit/transform decisions, line quality, and printed density;
5. exact structural hue and the artifact-to-background transition, including protected and unaffected edges;
6. title-emblem source, simplification, line material, scale, placement, and calm text-safe region;
7. flat reproduction mood and hard avoids.

Do not ask the image model to render the verified body copy. A short decorative word may be generated only when exact spelling is not mission-critical; otherwise leave all type for deterministic composition.

Generate the visual plate by default. The background may be ivory, gray, black, mineral, chromatic, or another artifact-responsive matte field; do not default to paper color. Preserve one added structural hue unless the artifact's material or requested mode justifies monochrome. The hue must alter balance, continuity, emphasis, or the reading path; it must not be a detached decorative swatch.

### 9. Build the Title Emblem and Typeset Verified Copy

Follow [typography-and-copy.md](references/typography-and-copy.md). Build or extract the title emblem before placing type. Use `scripts/build_title_emblem.py` when a reliable transparent subject or explicit mask is available; otherwise generate a constrained emblem separately and compare it with the source. Use a real font with the required glyph coverage. Place the emblem beside the title, then typeset the title, metadata, body, qualified object wording, and source note over the completed visual plate. Keep internal recognition labels, evidence notes, and confidence scores out of the poster. Add a verified English title or class term when useful, and include at least one verified numeric artifact fact whenever research supports it. Do not add a page number or decorative counter unless requested or structurally necessary for a multi-page output.

Use `scripts/typeset_poster.py` for the standard lower or side information panel when its layout fits. Inspect its output visually; it is a deterministic baseline, not a substitute for art direction. Use `scripts/inspect_image.py` to inspect dimensions and tonal clipping, and `scripts/validate_output.py` for basic output checks.

Do not use faux museum seals, fabricated accession marks, barcodes, QR codes, or institutional logos. Use a logo only when the user supplies it and authorizes its use.

### 10. Validate and Correct Once

Read [quality-gates.md](references/quality-gates.md). Inspect at normal size and thumbnail size. Check separately:

- identity and evidence;
- photographic fidelity;
- composition and material treatment;
- cultural and period fit;
- background color, edge transition, and title-emblem fidelity;
- exact text and glyph rendering;
- response completeness.

If a clear failure exists, make at most one targeted automatic correction. Correct only the observed failure. Never repair inaccurate text by asking the image model to redraw it.

## Hard Avoids

Avoid invented detail, speculative reconstruction presented as fact, erased damage, recolored patina, plastic surfaces, excessive sharpening, HDR halos, AI smoothing, mirrored ornament, false symmetry, clean vector clipping, sticker outlines, uniform feathering, glow halos, generic torn rectangles, fixed ivory-paper defaults, generic Chinese or Western motifs, mixed historical periods, unrelated grids or dots, pseudo-Asian symbols, generic classical columns or laurel decoration, fake archival metadata, decorative coordinates, unrequested page numbers or plate counters, poster-visible recognition notes or confidence labels, unsupported numbers, generic title icons, invented emblem detail, multiple competing accent hues, heavy paper shadows, curled corners, dense scrapbooking, glossy product photography, auction-catalog luxury, tourism advertising, logos, calls to action, neon, cinematic lighting, 3D mockups, depth of field, anime, cute cartoon styling, watermarks, and illegible or model-generated factual text.

## Default Output

Return:

1. the final poster;
2. the identification and confidence level;
3. a brief explanation of the photographic corrections and source-derived design idea;
4. a compact artifact record;
5. linked primary sources or a clear statement that external verification was unavailable;
6. any material uncertainty or unrecoverable photographic limitation.

Do not reveal the full generation prompt unless the user asks for it.

## Example Requests

- "Identify this bronze vessel and turn my museum photo into a researched paper-collage poster."
- "The label says this is a Northern Song celadon bowl. Verify the record and make a Chinese museum-catalog poster."
- "Improve the exposure without changing the patina, then create a bilingual detail-study poster about the inscription."
- "I do not know the exact object. Make a visual poster, but do not state an identity more specific than the evidence supports."
