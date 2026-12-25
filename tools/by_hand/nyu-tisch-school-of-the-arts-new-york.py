"""NYU Tisch School of the Arts, 721 Broadway at Waverly Place, Greenwich Village, New York (a twelve-storey
Renaissance Revival store and office building of 1894-96 by Robert Maynicke; bought by NYU in 1965, renovated for Tisch
from 1982 with the Tisch gift, Polshek Partnership).

The record is a school of New York University; by the organisation rule it is drawn as the building it occupies, its
head building at 721 Broadway. Tisch and the Gallatin School (715 Broadway / 1 Washington Place) share the block
between Broadway, Waverly Place, Mercer Street and Washington Place; it looks like one building but is four built at
the same time (NYU Local). This file draws only the northern half, the part OpenStreetMap names Tisch School of the
Arts (way 247842670, wikidata Q797078, NYC DoITT BIN 1088447, height 58.4 m), whose outline is kept. Gallatin
(way 247842671) is left out.

Sources: OpenStreetMap (outline, 58.4 m roof height from NYC building footprints); NYU Local, "Anatomy of a building:
Tisch and Gallatin" (12 storeys, 1896, four joined structures); tisch.nyu.edu history (1982 acquisition and
renovation); Landmarks Preservation Commission, NoHo Historic District report LP-2039 (architect, dates, 12 storeys,
the main cornice replaced with flat aluminium panels). Checked against the Commission's designation photographs
LP2039_253 to _263 (Broadway front in four views, and the corners at Waverly Place and at Mercer Street) and the Esri
aerial at zoom 20. They show a plain block to a level parapet; from the street only one plant box shows, at the
Broadway edge, and the white block on the Waverly Place half shows as a thin line over the parapet.

Published: the outline, 12 storeys, the 58.4 m maximum. Measured from two of the Broadway photographs (perspective,
against the mapped 27.1 m of front): parapet about 48.5 m, good to about 2 m; the Broadway plant box about 53.5 m. Plans
of the roof structures are from the aerial. Estimated: the white block at 53.5 m (from how little of it shows over the
parapet), the other plant boxes at 52.5 m, and that the mapped 58.4 m is the top of the water tanks on their legs.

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
        # the twelve-storey block on the mapped outline
        P(o[0], 0, 48.5),
        # the white block over the Waverly Place half, notched in the middle
        P(s.box(4.7, 27.3, 1.8, 14.3), 48.5, 53.5),
        P(s.box(27.3, 29.5, 7.5, 12), 48.5, 53.5),
        P(s.box(29.5, 44.5, 1.8, 14.3), 48.5, 53.5),
        # plant boxes along Broadway; the middle one is the one seen from the street
        P(s.box(49.5, 57.3, 9, 14.6), 48.5, 52.5),
        P(s.box(48.5, 58.7, 14.8, 18.2), 48.5, 53.5),
        P(s.box(49.7, 58, 23.8, 26.8), 48.5, 52.5),
        # timber water tanks (their legs drawn solid)
        P(s.circle(7.4, 17.5, 2.2, 16), 48.5, 58.4, 1.5, 'cone'),
        P(s.circle(42.9, 25, 2.2, 16), 48.5, 58.4, 1.5, 'cone'),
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
