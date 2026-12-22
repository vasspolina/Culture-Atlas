"""Kunstraum Dornbirn, the former Montagehalle (assembly hall) of the Rüsch-Werke turbine works, Jahngasse 9, in the
Stadtgarten, Dornbirn (built 1893 in brick on a rubble-stone lower storey; left unchanged when the works site became
the Stadtgarten in 1999-2000; exhibition hall of the Kunstraum since 2003).

One long hall under a low-pitched gabled roof of corrugated sheet, its ridge running north-west to south-east. The long
south-west side faces the paved forecourt shared with inatura; it has four tall round-arched windows (the entrance in
the first) in the stone lower storey, a string course, and paired small arched windows in the brick upper storey. The
north-west gable end holds the large arched lorry gate.

Sources: OpenStreetMap way 123655754 "Kunstraum Dornbirn" (wikidata Q1792596), traced from an orthophoto, about
35 x 19.6 m; the Esri World Imagery aerial shows the grey roof filling that outline, so the outline is taken as the
roof with its eaves. Photographs seen: Wikimedia Commons "KRD Montagehalle" (south-west side and north-west corner),
"KRD Blazy Adi Bereuter" (the interior towards the gable gate), "Kunstraum Dornbirn 1" to "3" (the steel gate and the
pool before it). Published: the hall is 30 m long and 14 m wide inside and 11.15 m (German Wikipedia: 11.5 m) high
(Kunstraum website, German Wikipedia). Estimated: walls about 1 m thick, so 32 x 16 m outside; eaves at 11.5 m; the
string course at about 6 m (from the photograph, where it sits at a little over half the wall); the roof's pitch about
17 degrees, so the ridge at about 14 m; eaves overhang about 1 m.

Frame: h.site(140.3) at the outline's centre: `along` runs south-east along the ridge, `out` runs south-west, towards
the forecourt, in metres.
"""

LAT, LON = 47.409583, 9.738937   # centre of the mapped outline
OUTLINE = [[9.7386962, 47.4096483], [9.7388897, 47.4097574], [9.7391869, 47.4095155], [9.7389836, 47.4094054],
           [9.7386962, 47.4096483]]

L, W = 16.0, 8.0        # half length and half width of the walls outside
EAVE, RIDGE = 11.5, 14.0
OVER = 1.0              # eaves overhang


def draw(h):
    s = h.site(140.3, LAT, LON)
    part = h.part
    p = [
        part(s.box(-L, L, -W, W), 0, 5.8),                        # rubble-stone lower storey
        part(s.box(-L - 0.2, L + 0.2, -W - 0.2, W + 0.2), 5.8, 6.2),  # string course
        part(s.box(-L, L, -W, W), 6.2, EAVE),                     # brick upper storey
        part(s.box(-L - OVER, L + OVER, -W - OVER, W + OVER), EAVE, RIDGE, RIDGE - EAVE, 'gabled'),
    ]
    g = [
        '...........',
        '...........',
        '.#########.',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 50, 'g': g}
