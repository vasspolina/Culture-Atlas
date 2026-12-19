"""Museum of Yugoslavia, Belgrade: its main building, the Museum of 25 May (Muzej 25. maj), Mihailo Mika Jankovic,
opened 25 May 1962 as the city's gift for Tito's seventieth birthday; facades and plateaus renewed to Dejan Todorovic's
design from 2022. The complex's other two buildings, the House of Flowers and the Old Museum, stand about 130 to 200 m
to the south and are not drawn here: the record's address (Mihaila Mike Jankovica 6) and its pin are this building's.

Sources: OpenStreetMap way 32809082 (named Muzej 25. maj), whose outline is a clean 60 by 30.5 m block with a rear
annex, kept as it is; Esri aerial imagery, which shows three roofs side by side (two wings and a raised central strip
about 21 m wide running back to about 37 m, casting a shadow on the north-west wing) and a lower service court
behind; photographs on Wikimedia Commons of the north-east front from the plaza, close and far ("Museum of
Yugoslavia.jpg", "Muzej Jugoslavije 001.jpg", "25 May Museum ... May 2008.jpg", "Museum 25 Maj Belgrade.JPG") and
from under the portico. They show a ground floor set back behind a row of round columns, a glazed first floor band
running round the building under a thin flat roof slab, a stone mosaic panel across the middle of that band, and above
it a glazed clerestory under a wide overhanging roof slab.

No dimensions are published that I found. Estimated from the close front photograph, scaled on the 60 m frontage:
columns about 4.3 m, wing roof about 10.5 m, clerestory roof about 13.7 m above the entrance floor; column spacing about
5.5 m (eleven on the front); the rear annex's height (5 m) is a guess from the aerial. The terrace and steps in front
are not drawn.

`along` runs along the north-east front from its north-west corner (along = 0) to its south-east corner (60); `out`
runs south-west into the building, from the front (out = 0) to the back of the wings (30.5) and of the annex (49.1).
"""


def draw(h):
    s = h.site(127.5, 44.7882689, 20.4518363)
    part = h.part
    p = []
    # The ground floor, set back behind the columns on the front and the ends.
    p.append(part(s.box(2.0, 58.0, 4.0, 30.5), 0, 4.3))
    # The round columns: eleven along the front, two under each end.
    for i in range(11):
        p.append(part(s.circle(2.5 + 5.5 * i, 1.2, 0.35, 12), 0, 4.3))
    for a in (0.9, 59.1):
        for o in (10.0, 20.0):
            p.append(part(s.circle(a, o, 0.35, 12), 0, 4.3))
    # The first floor: the glazed band round the whole block, under a thin roof slab that overhangs it.
    p.append(part(s.box(0.0, 60.0, 0.0, 30.5), 4.3, 9.9))
    p.append(part(s.box(-0.6, 60.6, -0.6, 31.1), 9.9, 10.5))
    # The central strip, carrying the mosaic on its front and running back past the wings.
    p.append(part(s.box(20.0, 41.0, 4.0, 37.0), 0, 4.3))
    p.append(part(s.box(20.0, 41.0, 0.0, 37.0), 4.3, 10.5))
    # The clerestory on top of it, set slightly back, and its wide overhanging roof slab.
    p.append(part(s.box(21.0, 40.0, 1.0, 36.0), 10.5, 12.9))
    p.append(part(s.box(18.8, 42.2, -1.0, 38.0), 12.9, 13.7))
    # The lower annex behind, as OpenStreetMap outlines it.
    p.append(part(s.ring([(18.7, 30.5), (18.7, 40.7), (13.5, 40.7), (13.5, 49.1), (39.7, 49.1), (39.7, 30.5)]), 0, 5.0))
    # The ground the building covers: OpenStreetMap way 32809082.
    o = [[20.4517873, 44.7879481], [20.4517101, 44.7878768], [20.4516578, 44.7879053], [20.4515932, 44.7878455],
         [20.4517045, 44.7877848], [20.4518566, 44.7877019], [20.4519521, 44.7877901], [20.4520013, 44.7878356],
         [20.4522043, 44.7877249], [20.4524381, 44.7879409], [20.4520935, 44.7881288], [20.4518363, 44.7882689],
         [20.4515998, 44.7880503], [20.4517873, 44.7879481]]
    # Its mark: the front from the plaza, the clerestory's cap over the band with its mosaic, on columns.
    mark = ['..#######..',
            '...#.#.#...',
            '###########',
            '#.#.###.#.#',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the plaza: the front faces north-east, so the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 217.5, 'g': mark}
