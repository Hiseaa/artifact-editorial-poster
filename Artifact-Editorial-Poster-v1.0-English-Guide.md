# Artifact Editorial Poster 1.0

**Chinese name: 器物纸志**  
**Invocation: `$artifact-editorial-poster`**

Artifact Editorial Poster transforms museum and heritage-object photographs into researched editorial posters. Starting from an object photograph or name, it can identify or confirm the object, retrieve authoritative records, improve the photograph conservatively, derive a visual language from the object itself, and typeset accurate Chinese, English, or bilingual copy.

## Core capabilities

### Object identification

- Reads form, material, ornament, inscriptions, labels, mounts, and museum clues.
- Accepts either an unknown photograph or a user-supplied object name.
- Separates confirmed, probable, and unknown identities.
- Falls back to a defensible class, period, or material when a specific identity cannot be supported.

### Authoritative research

- Prioritizes museum catalogues, heritage institutions, archaeological reports, and primary records.
- Verifies dates, materials, dimensions, weight, provenance, findspot, institution, and accession number.
- Keeps conflicting records separate instead of combining them into a synthetic claim.
- Includes verified numeric facts such as dimensions, dates, or weight when available.

### Faithful photo enhancement

- Corrects exposure, white balance, shadow readability, and local contrast.
- Reduces reflections, display distractions, phone UI, and irrelevant backgrounds.
- Preserves silhouette, material, patina, wear, damage, restoration evidence, and visible ornament.
- Avoids plastic smoothing, excessive sharpening, HDR halos, and unsupported reconstruction.

### Object-derived art direction

- Derives the background, line quality, graphic field, and accent color from the object's period, material, form, function, and ornament.
- Does not default to ivory paper or generic cultural decoration.
- Creates local artifact-to-background transitions using source-derived lines, particles, or material textures.
- Places a custom title emblem beside the object name, reduced from the object's actual silhouette or diagnostic detail.

### Accurate editorial typography

- Supports Chinese, English, and bilingual layouts.
- Typesets titles, dates, dimensions, materials, body copy, and English microtype with real fonts.
- Keeps verified text separate from image generation to reduce spelling and glyph errors.
- Omits page numbers, recognition notes, confidence labels, fake museum marks, QR codes, and decorative counters unless explicitly requested.

### Quality control

- Reviews identity, evidence, photographic fidelity, cultural fit, design, and typography separately.
- Checks glyphs, spelling, units, line breaks, clipping, overlap, contrast, and thumbnail readability.
- Produces a high-resolution PNG suitable for screen presentation and print-oriented use.

## How to use

### Identify an unknown object and create a Chinese poster

```text
Use $artifact-editorial-poster to identify this object and create a Chinese editorial poster.
Derive the background, edge transition, and title emblem from the object's own period,
material, silhouette, and ornament. Do not use generic cultural decoration.
```

### Start from a known name

```text
Use $artifact-editorial-poster on this photograph.
The object is the Sword of Goujian. Verify the museum record and create a Chinese poster.
```

### Create a bilingual layout

```text
Use $artifact-editorial-poster to create a Chinese-English museum poster.
Keep Chinese primary and use English for the subtitle and microtype.
Include verified date, dimensions, and holding institution.
```

### Use conservative identification

```text
Use $artifact-editorial-poster to make a poster.
If the exact identity cannot be confirmed, state only the defensible object class and period.
Do not guess provenance or dimensions.
```

### Revise an existing result

```text
Keep the existing copy and layout. Change only the artifact-to-background edge transition.
```

or:

```text
Regenerate only the title emblem so it matches the object's true silhouette more closely.
```

## Recommended inputs

- A clear primary view of the object.
- A label, museum name, gallery, or accession number.
- Reverse, underside, inscription, and detail photographs when available.
- Preferred language, aspect ratio, and known object name.

More complete evidence improves identification, research, and visual fidelity. With only one photograph, the skill treats unseen areas as limitations and does not present generated imagery as conservation, measurement, or inscription evidence.

## Default deliverables

A complete run normally returns:

1. a high-resolution editorial poster;
2. the object identification and confidence level;
3. a short explanation of photo corrections and source-derived art direction;
4. a compact record of date, material, dimensions, provenance, and institution;
5. linked authoritative sources;
6. any important uncertainty or unrecoverable photographic limitation.

## Intended use

Artifact Editorial Poster supports bronzes, ceramics, jade, metalwork, sculpture, textiles, armour, weapons, paintings, manuscripts, religious images, archaeological finds, and other museum or heritage objects.

It is intended for editorial presentation, museum-visit records, cultural communication, and portfolio work. It does not replace professional authentication, conservation assessment, scholarly measurement, or restoration documentation.

