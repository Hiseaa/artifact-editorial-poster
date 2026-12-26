# Contextual Art Direction

## Contents

1. Evidence hierarchy
2. Contextual Art Direction Card
3. Cultural and period fit
4. Background color field
5. Artifact-to-background transition
6. Title emblem
7. Failure corrections

## Evidence Hierarchy

Let the artifact determine the design. Use evidence in this order:

1. visible form, material, ornament, inscription, construction, damage, color, and negative space of the current artifact;
2. other reliable views or technical records of the same artifact;
3. closely matched objects from the same period, region, class, material, and function;
4. documented contemporary writing, architecture, print, ornament, or craft conventions;
5. neutral editorial geometry when stronger evidence is unavailable.

Broad categories such as Chinese, Western, ancient, classical, sacred, or folk may narrow candidate languages but may not supply decoration by themselves. Never infer a motif merely from nationality or continent.

## Contextual Art Direction Card

Resolve:

- culture, region, and period;
- object class, material, technique, and function;
- ritual, funerary, sacred, domestic, court, industrial, or everyday context;
- defining silhouette, center of gravity, dominant axis, and diagnostic details;
- verified ornament unit, inscription rhythm, construction logic, and material trace;
- native palette, value range, and meaningful minor color;
- suitable line behavior, background relationship, edge transition, and title-emblem source;
- culturally sensitive signs that must remain contextual rather than decorative;
- evidence level for every major graphic decision.

Use the following source tags in internal notes: `object-contour`, `internal-structure`, `ornament-unit`, `inscription-rhythm`, `material-trace`, `functional-geometry`, `period-context`, or `neutral-editorial`.

Apply the genericity test: if a major graphic could move unchanged to several unrelated objects, replace it with a more specific source-derived form.

## Cultural and Period Fit

Select line and ornament behavior from the combined evidence, not from a fixed East/West mapping.

Examples are reasoning patterns, not templates:

- derive a Chinese bronze composition from casting divisions, vessel profile, verified ornament rhythm, or inscription blocks rather than automatic red, gold, clouds, seals, or key patterns;
- derive a Han wooden figurine composition from crown axis, posture, garment edge, surviving paint, and carved wood rather than generic calligraphy;
- derive a celadon composition from lip-to-foot curvature, glaze value, incision, or crackle only when present;
- derive a Greek ceramic composition from vessel profile and verified painted bands rather than generic columns or laurel leaves;
- derive a Roman sculpture composition from pose, drapery direction, base relationship, stone cut, or documented inscription rather than automatic pediments;
- derive a manuscript composition from writing block, ruling, ink behavior, binding, and verified marginal structure rather than generic parchment decoration.

Do not mix periods for atmosphere. Do not convert sacred, funerary, ancestral, or restricted imagery into repeat wallpaper. When contextual evidence is weak, use neutral editorial structure and say less.

## Background Color Field

Treat the background as a matte editorial field, not necessarily natural paper. Build a Background Color Decision:

- artifact dominant and minor colors;
- material color and surface response;
- lightest and darkest protected regions;
- display-background colors to remove rather than preserve;
- title and body contrast requirements;
- desired emotional temperature;
- selected relationship and exact background value;
- texture material, if any;
- expected effect on perceived artifact color.

Choose one relationship:

- **Material resonance:** adjust a color found in the artifact material.
- **Minor-color expansion:** enlarge a small but meaningful source color.
- **Temperature counterpoint:** use a restrained warm/cool counterfield.
- **Focused complement:** use a low-competition complementary field to clarify silhouette.
- **Archival neutral:** use ivory, warm gray, cool gray, charcoal, mineral black, gray-green, brown-black, or blue-black when neutrality serves evidence.

Paper may be ivory, gray, black, mineral, or chromatic. Preserve matte print behavior through subtle grain, pigment, fiber, or ink absorption only when it fits the artifact. Do not force visible paper fibers onto every result.

Reject a background that:

- changes the apparent artifact color materially;
- weakens silhouette or text contrast;
- reads as product photography, luxury packaging, or a fashionable swatch;
- exists only to feel premium or antique;
- competes with the artifact at thumbnail size.

Apply the background-removal test: replace it mentally with neutral gray. If the chosen field does not improve material, silhouette, context, hierarchy, or reading, redesign it.

## Artifact-to-Background Transition

Build three layers:

1. **Artifact Core:** preserve truthful photographic evidence.
2. **Transition Band:** connect selected artifact edges to the field.
3. **Background Field:** receive the continuation through color, line, rhythm, or material.

Choose one primary transition:

- **Natural contour:** direct contact with only subtle ink bite or grain.
- **Tonal dissolution:** controlled value or temperature passage without losing diagnostic contour.
- **Material continuation:** extend verified corrosion, wood grain, glaze flow, weave, stone cut, or pigment behavior sparsely.
- **Ornament continuation:** carry one real ornament unit across the edge, then simplify or break it.
- **Chromatic bridge:** let a meaningful source color cross into the background.
- **Layered print handoff:** use source-appropriate halftone, dry ink, rubbing, abrasion, or misregistration.
- **Partial overlap:** let a source-derived line or title emblem pass behind or across one safe edge.

Keep the transition local. Affect approximately 25–60% of the visible perimeter and leave the rest naturally legible. Use one to three pressure points. Keep the active band generally around 0.5–2.5% of the canvas short edge; a sparse material continuation may extend farther while losing density.

Protect inscriptions, faces, iconography, ornament, joins, damage, tool marks, edges required for identification, and any uncertain boundary. Never use a uniform white outline, glow, blur halo, complete sticker border, uniform feather, heavy shadow, or identical tear on every edge.

Apply the continuity test: removing the transition should weaken the connection among artifact, field, and reading path. If nothing changes, the effect is decorative.

## Title Emblem

Place a compact source-derived line drawing beside, above, or partly aligned with the object title. Treat it as part of the title unit, not a floating icon.

Build a Title Emblem Card:

- exact source feature;
- two to five diagnostic structures to preserve;
- details to omit;
- visible missing or asymmetric features that must remain;
- open or closed contour;
- one to several broken strokes;
- line material and exact color;
- scale, alignment, and spacing relative to the title;
- relationship to the background field or main artifact.

Choose the source in this order:

1. complete diagnostic silhouette;
2. distinctive top, side, handle, foot, aperture, crown, wing, or profile;
3. verified ornament fragment;
4. inscription block or rhythm without inventing characters;
5. functional pose or structural relationship.

Remove approximately 70–90% of descriptive detail. Preserve two to five diagnostic structures. Do not add unseen parts, repair losses, impose symmetry, reproduce shading, or turn a complex object into a generic vessel, figure, sculpture, or icon.

Size the emblem at roughly 0.8–1.8 times the title height and usually no more than 35% of the title width. Keep about one body-text size to one title-character width between emblem and title. It may share a baseline, vertical axis, or one endpoint with the title/background structure. Keep it subordinate to the artifact and title.

Match line behavior to evidence: cast or rubbing-like for bronze; soft incised or granular for pottery; restrained curvature for ceramics; carved or grain-aware for wood; broken chisel line for stone; warp/weft or stitch logic for textile; engraved line for metal; drawing or print line for sculpture and manuscript when historically justified.

Prefer `scripts/build_title_emblem.py` when a reliable alpha channel or explicit mask exists. If the source background is complex and no mask is available, do not guess a contour through automatic thresholding. Create a tightly constrained line drawing separately, then compare it against the artifact before use.

## Failure Corrections

- **Generic cultural styling:** remove broad cultural symbols; rebuild from the object's contour, material, ornament, or period evidence.
- **Period mismatch:** remove anachronistic type, line, or decoration.
- **Background mismatch:** reselect from material resonance, minor-color expansion, counterpoint, complement, or neutral.
- **Artifact color contamination:** reduce background chroma or change value/temperature.
- **Sticker edge:** remove white outline, glow, uniform feather, and complete border; restore local source-derived transition.
- **Weak transition:** connect one real material, ornament, contour, or color across a safe edge.
- **Generic title icon:** rebuild from the object's most diagnostic source feature.
- **Over-detailed emblem:** remove at least half the internal lines.
- **Invented emblem detail:** delete every unsupported form and preserve visible asymmetry or loss.
- **Emblem dominance:** reduce scale, contrast, density, or distance from the title.
