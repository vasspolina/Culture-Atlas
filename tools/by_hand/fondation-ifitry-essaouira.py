"""Fondation Ifitry, artists' residency on the coast road from Essaouira to Safi (RR301), Morocco (founded 2008 by the
artist and publisher Mostapha Romli, a foundation from 2014), opposite the Centre d'art contemporain d'Essaouira.

No architect is recorded. The Casablanca Biennale's page on the residency describes twelve pavilions facing the ocean,
of 20 to 120 m2 each, with white walls, gardens and a swimming pool; press pieces put the place at Ifitry, about 40 km
(the Biennale says 50 km) from Essaouira towards Safi, in the rural commune of Akermoud. Neither OpenStreetMap,
Nominatim, GeoNames nor Wikidata names it, so the site was found from the aerial view: about 53 km by road north of
Essaouira (28 km past Moulay Bouzerktoune), where RR301 comes back to the cliff over the long beach, a walled strip runs
from the road down to the cliff top with a row of about fifteen small flat-roofed pavilions, dark grey roofs with white
rims, along its north-east side, and lush walled gardens beside them: the same grey gravel roofs, white crenellated
parapets and hedged lawns seen in the Biennale's photograph of the residency from a roof terrace, looking out to sea,
and in its photograph of the roadside entrance (sign tower, white carport, crenellated walls, the ocean beyond).
That identification is a judgement from the photographs and the aerial view, not a mapped name. The record's pin
(31.62, -9.67, rounded) lies about 27 km to the south-west, near Moulay Bouzerktoune; the residency is at about
31.8402, -9.5327.

Sources: Esri World Imagery at about 0.5 m a pixel (positions and sizes of every block); the Biennale's photographs
(heights and roofs). Published: twelve pavilions of 20 to 120 m2, white walls, ocean-facing. Estimated: everything
else: plan sizes read from the aerial view, single-storey pavilions about 3.6 m to the parapet, the larger white block
at the cliff end 6.5 m with a small dome (the photograph shows one near the beach), the block by the road from which
the photograph seems taken 7 m, the entrance sign tower 6 m.

`along` runs north-west (bearing 299) down the strip from the road (along = -100) to the cliff top (along = 115);
`out` runs north-east across it, from the lane on the south-west side of the pavilions (out = -6) to the strip's
north-east wall (out = 25).
"""

LAT, LON = 31.84016, -9.532743

# (along from, along to, out from, out to, top): each block read from the aerial view.
PAVILIONS = [
    (62, 71, 10, 18, 3.6), (61, 70, 1, 9, 3.6),
    (46, 55, 8, 16, 3.6), (46, 55, -1, 6, 3.6),
    (32, 40, 4, 12, 3.6), (32, 41, -4, 3, 3.6),
    (18, 27, 2, 10, 3.6), (18, 26, -4, 2, 3.4),
    (3, 16, -1, 11, 4.2),
    (-15, -6, -5, 4, 3.6),
    (-16, -7, 16, 25, 3.6), (-33, -22, 12, 24, 3.6),
    (-31, -23, -6, 7, 3.6),
    (-51, -39, -8, 2, 3.6),
    (-75, -65, -22, -11, 3.6),
    (-27, -19, -33, -25, 3.2), (-40, -34, -34, -27, 3.2),
]


def draw(h):
    s = h.site(299, LAT, LON)
    part = h.part
    p, o = [], []

    def block(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        ring = s.box(a0, a1, o0, o1)
        p.append(part(ring, base, top, roof, shape))
        if base == 0:
            o.append(ring)

    # The row of pavilions along the lane, each a white single-storey cube with a parapet round a flat roof.
    for a0, a1, o0, o1, top in PAVILIONS:
        block(a0, a1, o0, o1, top)
    # The larger white block at the cliff end, two storeys, with a small dome near the beach, and its grey annexe.
    block(76, 92, 4, 20, 6.5)
    block(82, 86, 10, 14, 8.6, base=6.5, roof=2.1, shape='dome')
    block(88, 96, 0, 12, 3.6)
    # By the road: the larger block of two storeys with a roof terrace, its low wing, and the entrance sign tower.
    block(-70, -55, 7, 21, 7.0)
    block(-73, -63, -1, 7, 3.6)
    block(-92, -88, 6, 10, 6.0)

    # Its mark: white cubes with crenellated parapets stepping down towards the sea.
    mark = ['...........',
            '...........',
            '#.#........',
            '###.#.#....',
            '###.###....',
            '###.###.#.#',
            '###.###.###',
            '###########',
            '...........']
    # Looking south-east, from the beach and the sea, at the pavilions' ocean fronts.
    return {'o': o, 'p': p, 'v': 119, 'g': mark}
