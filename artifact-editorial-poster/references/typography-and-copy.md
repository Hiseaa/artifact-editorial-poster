# Typography and Copy

## Contents

1. Editorial record
2. Copy rules
3. Language and translation
4. Hierarchy
5. Deterministic typesetting
6. Sources and uncertainty
7. Poster-surface exclusions
8. Numeric facts and English naming

## Editorial Record

Build copy only from the Evidence Ledger. Include fields when supported:

- preferred object title;
- verified translated title or transliteration;
- date, period, culture, or attribution;
- material and technique;
- dimensions;
- findspot or provenance;
- holding institution and accession number;
- concise interpretation;
- one to three observation points;
- source note and uncertainty language.

Do not fill empty fields for visual symmetry.

Keep the Evidence Ledger, Identification Card, search trail, and confidence score internal. They support the copy but are not poster copy.

## Copy Rules

Keep the poster concise:

- Chinese body: usually 50–120 Han characters.
- English body: usually 35–90 words.
- Observation points: one short sentence or phrase each.
- Use a companion catalog page instead of shrinking a long essay into the poster.

Lead with the object, not generic mood. Prefer concrete descriptions of material, construction, use, imagery, or historical context. Avoid marketing language, mystical generalization, tourism copy, and invented quotations.

Preserve qualifiers such as `attributed to`, `probably`, `possibly`, `circa`, `late`, `reign mark`, and `traditionally identified as`. Do not edit uncertainty out for elegance.

## Language and Translation

Follow the user's language. For a Chinese-speaking user, default to Chinese unless requested otherwise. Use bilingual copy only when requested or clearly useful.

- Preserve official titles and culturally specific object terms.
- Use an institution's published translation when available.
- If authoring a translation, label it as a translation when ambiguity matters.
- Keep names, reign periods, cultures, and transliterations consistent.
- Do not produce a confident English object class from an uncertain Chinese term, or vice versa.
- Reproduce inscriptions only from a reliable transcription; never transcribe obscured writing from visual guesswork.
- A verified official English title may function as a subtitle or small typographic counterpoint. When no official English title exists, use only a conservative object-class translation whose scope matches the evidence, such as `Horse Armour (Bard)`. Do not invent Latinate, archaic, or curatorial-sounding names.

## Hierarchy

Default order:

1. object title;
2. date, period, culture, or attribution;
3. concise interpretive body;
4. material, dimensions, institution, accession, and provenance;
5. source or uncertainty note.

Do not add a page number, folio, issue number, plate number, catalog counter, or isolated decorative numeral in a single-poster deliverable unless the user explicitly requests it. Page numbering is appropriate only for a genuine multi-page sequence that needs navigation.

Use title case or sentence case appropriate to the language; avoid advertising-sized all-caps. Place factual text in a quiet region with sufficient contrast. Keep it away from defining silhouette turns, inscriptions, faces, iconography, and diagnostic ornament.

Create hierarchy through scale, weight, spacing, and alignment. Use no more than two type families unless the design has a documented reason. A restrained serif/Song face plus a neutral sans or monospaced metadata face is a reliable baseline.

## Deterministic Typesetting

Never rely on an image model for factual copy. Generate a text-safe visual plate, then composite type with a real font.

Use `scripts/typeset_poster.py` when its standard panel suits the design. Supply UTF-8 JSON with:

```json
{
  "title": "Object title",
  "subtitle": "Period · material",
  "body": "Verified concise description.",
  "metadata": ["Museum", "Accession number", "Dimensions"],
  "source": "Source: official collection record"
}
```

Use a non-empty string for `title`. Optional `subtitle`, `body` and `source` fields take strings. Supply `metadata` as a string or a list of strings. Omit unknown fields.

The script supports a bottom or side panel, explicit text and panel colors, and user-supplied TrueType/OpenType fonts. Margins scale automatically. For Chinese, pass a font with CJK coverage. Do not bundle a font unless its license permits redistribution.

After typesetting:

- compare every line with the Editorial Record;
- inspect for missing glyph boxes, clipping, overlap, and low contrast;
- verify punctuation, dates, dimensions, accession numbers, diacritics, and line breaks;
- inspect at final display size and at 25% scale.

Apply subtle ink integration only after text correctness is secured. Do not degrade small type until facts become ambiguous.

## Sources and Uncertainty

The poster may use a compact source line or source number. The accompanying response should provide direct links and enough source titles for verification.

Do not use fake catalog stamps, pseudo-accession numbers, decorative coordinates, false dates, barcodes, QR codes, or institutional seals. If identity is medium confidence, place the qualifier near the title or date, not only in a distant footnote.

## Poster-Surface Exclusions

Never place workflow or diagnostic language on the poster, including:

- `识别依据` / `identification basis`;
- `识别置信度` / `confidence`;
- candidate comparisons, OCR notes, search terms, evidence-tier labels, or research status;
- explanations of why the object was identified;
- statements that the image was AI-enhanced or generated.

If uncertainty changes the public fact, express it naturally in the fact itself: `约16世纪`, `可能为`, `传`, `attributed to`, `probably`, or `circa`. If even qualified wording would mislead, reduce the title to the defensible object class. Keep fuller identification discussion in the accompanying response when useful.

## Numeric Facts and English Naming

When identity and research are supported, include at least one meaningful verified number in the poster. Prefer two different quantitative fields when available and when they do not overcrowd the layout:

1. exact year, date range, century, reign range, or archaeological phase;
2. dimensions or weight with units and source-preserved precision;
3. production, acquisition, excavation, or discovery year when historically relevant;
4. a verified object-specific count, such as folios, panels, components, or inscription lines.

Do not count the poster version, page number, decorative coordinates, or accession number as the required quantitative fact. An accession number may still appear when useful and verified. Never infer dimensions from the photograph, convert an approximate century into false precision, or borrow measurements from a similar object. If no reliable number is available, omit it and disclose that limitation outside the poster.

Pair Chinese display type with a restrained verified English name or class term when it improves rhythm, scale contrast, or international readability. Keep the English subordinate to the Chinese title unless the user requests a bilingual poster. Check capitalization, parentheses, diacritics, and object-class terminology deterministically.
