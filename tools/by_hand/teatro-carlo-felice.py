"""Teatro Carlo Felice, Genoa (Carlo Barabino, 1825-1828; rebuilt by Aldo Rossi, Ignazio Gardella and Fabio Reinhart, 1987-1991).

Sources: OpenStreetMap's footprints of the theatre (way 24033163) and of its stage tower (way 228969910, height 63),
taken from the API, since the theatre has no mapped file here; the Italian Wikipedia article; museionline.info for the
tower's height; two Wikimedia Commons photographs ("Teatro Carlo Felice, Genova, complesso intero.jpg", the corner on
Piazza De Ferrari with the tower behind; "Teatro Carlo Felice - Genova - foto 5.jpg", the gabled front with its stone
portico). Rossi kept Barabino's Doric pronaos and the stone portico, rebuilt the front volume almost as it was, and
put the stage, dressing rooms and rehearsal rooms in a large tower at the back.

Published: the tower's 63 m. From the footprints: the tower about 39 by 39.5 m, the Barabino block 57 by 38 m, the
pronaos 19 m wide and 9 m deep. Estimated from the photographs: the portico 8.5 m, the main cornice 17 m, the attic with
its lunettes to 22 m, the gable's ridge 29 m, the pronaos columns 11 m with entablature and attic to 16.5 m, the tower's
projecting cornice and low lid, and the thin cone of Rossi's lantern above the foyer.

`along` runs from the stage tower towards Via XXV Aprile, north-west, with the long sides; `out` runs north-east,
from the side on Piazza De Ferrari (out = 0, the pronaos beyond it) to the side on Passo Eugenio Montale (out = 43.4).
"""


def draw(h):
    s = h.site(307.7, 44.40772, 8.93521)
    part = h.part
    p = []
    # The stage tower: one square block, a projecting cornice and a low lid, to 63 m.
    p.append(part(s.box(-16.0, 23.0, 0.0, 39.5), 0, 58.5))
    p.append(part(s.box(-17.5, 24.5, -1.5, 41.0), 58.5, 60.5))
    p.append(part(s.box(-15.0, 22.0, 1.0, 38.5), 60.5, 63.0, 2.5, 'hipped'))
    # Barabino's block: walls to the main cornice, the attic with its lunettes, the gabled roof whose end faces the street.
    p.append(part(s.box(23.0, 75.0, 0.0, 38.3), 0, 17.0))
    p.append(part(s.box(23.0, 75.0, 0.5, 37.8), 17.0, 22.0))
    p.append(part(s.box(23.0, 75.0, 0.5, 37.8), 22.0, 29.0, 7.0, 'gabled'))
    # The stone portico across the gabled front, with a terrace on top, and the low arcade along the north-east side.
    p.append(part(s.box(75.0, 80.1, 1.3, 38.3), 0, 8.5))
    p.append(part(s.box(-12.7, 69.5, 38.3, 43.4), 0, 8.5))
    # The Doric pronaos on Piazza De Ferrari: six columns in front and one behind at each end, under entablature and attic.
    for a in (53.2, 56.6, 60.0, 63.4, 66.8, 70.2):
        p.append(part(s.circle(a, -7.9, 0.75, 12), 0, 11.0))
    for a in (53.2, 70.2):
        p.append(part(s.circle(a, -4.0, 0.75, 12), 0, 11.0))
    p.append(part(s.box(52.0, 71.4, -8.9, 0.0), 11.0, 13.5))
    p.append(part(s.box(52.3, 71.1, -8.6, 0.0), 13.5, 16.5))
    # Rossi's lantern: a thin cone that rises over the ridge above the foyer.
    p.append(part(s.circle(61.0, 19.0, 1.8, 12), 26.0, 35.0, 9.0, 'cone'))
    o = s.ring([(-16.0, 0.0), (52.0, 0.0), (52.0, -8.9), (71.0, -8.9), (71.0, 1.3), (80.1, 1.3), (80.0, 38.3),
                (69.5, 38.3), (69.5, 43.4), (-12.7, 43.4), (-12.7, 39.5), (-16.0, 39.5)])
    # Its mark: the gabled front over its portico, the tower standing behind with its broad cornice.
    mark = ['......#####',
            '.......###.',
            '.......###.',
            '...#...###.',
            '..###..###.',
            '.#####.###.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Piazza De Ferrari, as in the corner photograph: the pronaos, the gabled front and the tower behind.
    return {'o': [o], 'p': p, 'v': 65, 'g': mark}
