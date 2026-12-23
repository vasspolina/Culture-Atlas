"""NYU Tisch School of the Arts, 721 Broadway at Waverly Place, Greenwich Village, New York (a twelve-storey
neoclassical loft building completed in 1896; bought by NYU in the 1960s, renovated for Tisch from 1982 with the
Tisch gift, Polshek Partnership).

The record is a school of New York University; by the organisation rule it is drawn as the building it occupies, its
head building at 721 Broadway. Tisch and the Gallatin School (715 Broadway / 1 Washington Place) share the block
between Broadway, Waverly Place, Mercer Street and Washington Place; it looks like one building but is four built at
the same time (NYU Local). This file draws only the northern half, the part OpenStreetMap names Tisch School of the
Arts (way 247842670, wikidata Q797078, NYC DoITT BIN 1088447, height 58.4 m), whose outline is kept. Gallatin
(way 247842671) is left out. The record's pin (40.72782, -73.98847) is in the East Village, about 500 m south-east.

Sources: OpenStreetMap (outline, 58.4 m roof height from NYC building footprints); NYU Local, "Anatomy of a building:
Tisch and Gallatin" (12 storeys, 1896, four joined structures); tisch.nyu.edu history (1982 acquisition and
renovation); Esri World Imagery at zoom 19 (roof: a large white raised block over the Waverly Place half, smaller
plant boxes towards the south-east, two timber water tanks). No ground photograph was seen. Published: the outline,
12 storeys, the 58.4 m maximum. Estimated: the main roof at 52 m (12 loft storeys of about 4.3 m), the raised white
block to 58.4 m and its plan, the plant boxes at 55 m, the water tanks 2.2 m in radius to 59 m.

Frame: the site sits at the north-west corner on Waverly Place; `along` runs east-south-east along Waverly Place
to Broadway (bearing 122), `out` runs south-south-west into the block, parallel to Broadway.
"""

LAT, LON = 40.7298629, -73.9940472   # north-west corner, on Waverly Place


def draw(h):
    s = h.site(122, LAT, LON)
    P = h.part
    o = [[[-73.9939212, 40.7295106], [-73.9938982, 40.7295377], [-73.9940486, 40.7296117], [-73.9940726, 40.7295835],
          [-73.9942222, 40.7296571], [-73.9940472, 40.7298629], [-73.9936391, 40.7296622], [-73.993453, 40.7295707],
          [-73.993627, 40.7293659], [-73.9939212, 40.7295106]]]
    parts = [
        # the twelve-storey loft block on the mapped outline
        P(o[0], 0, 52),
        # the raised white block over the Waverly Place half, in two steps of plan
        P(s.box(2, 25, 2, 15), 52, 58.4),
        P(s.box(25, 46, 2, 13), 52, 58.4),
        # plant boxes towards Broadway and the south-east
        P(s.box(48, 57, 8, 14), 52, 55.5),
        P(s.box(45, 55, 17, 23), 52, 55),
        # timber water tanks on the roof
        P(s.circle(6, 18, 2.2, 16), 52, 59, 1.5, 'cone'),
        P(s.circle(41, 24.5, 2.2, 16), 52, 59, 1.5, 'cone'),
    ]
    g = ['...........',
         '.....#.....',
         '#########..',
         '#########..',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': o, 'p': parts, 'v': 255, 'g': g}
