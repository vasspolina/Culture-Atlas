"""Kunstpalast, Ehrenhof 4-5, Dusseldorf (Wilhelm Kreis, 1925-26, for the GeSoLei exhibition; rebuilt inside by
Oswald Mathias Ungers, 1999-2000).

The museum is the northern half of the Ehrenhof ensemble: three brick and stone wings round a court with a round
fountain, open to the south towards the NRW-Forum and the Tonhalle. The west wing (collection, Glasmuseum Hentrich)
has the main entrance in a raised stone centre; the north wing is crossed by a passage under a bridge block carrying
the Aurora figure; the east wing (exhibitions, Robert-Schumann-Saal) has the ARTIBUS portal facing the fountain and,
behind it, Ungers's glazed rotunda with a low pointed cap; tall corner pavilions close the two wings at the south,
and a lower library wing runs south from the south-west corner.

OpenStreetMap outlines the ensemble well (ways 23445572 and 300328777, both 'Ehrenhof-Ensemble', at one height of
14 m); the outline is kept here, simplified, from those ways. Sources: the Lageplan board at the museum and photographs
on Wikimedia Commons (the court looking north to the passage, the west-wing entrance across the fountain, the ARTIBUS
portal, the east wing with the rotunda from the north-west), and Esri aerial imagery for the roofs: skylight strips on
the west and east wings, the rotunda's circle (about 19 m across) at the pin. No heights are published; all are
estimated from the photographs against people and storeys: wings 13.5 m to the cornice, corner pavilions and entrance
blocks 15 to 16.5 m, rotunda 19 m with its cap to 21.5 m, library wing 8 m.

`along` runs north (bearing 0), `out` runs east; the pin (Museum Kunstpalast node) is the origin, in the east wing
at the rotunda. The court lies between out = -72 and out = -8, along = -53 to 51; the fountain is at out = -40.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    # The outline, from OpenStreetMap (out, along pairs read off the two ways, slightly simplified).
    west = [(-88.2, 66.0), (-88.1, -67.9), (-77.4, -68.0), (-77.5, -91.0), (-81.6, -91.0), (-81.6, -99.9),
            (-68.3, -99.8), (-68.3, -91.7), (-63.4, -91.7), (-63.5, -67.8), (-50.6, -67.8), (-50.7, -52.9),
            (-72.1, -52.6), (-72.2, -22.1), (-67.1, -22.1), (-67.3, -5.9), (-68.7, -5.9), (-68.7, 4.4),
            (-67.1, 4.4), (-67.0, 20.6), (-72.0, 20.6), (-72.0, 51.1), (-10.1, 51.1), (-10.1, 66.1)]
    east = [(-10.1, 66.1), (-10.1, 51.1), (-8.2, 51.1), (-8.0, 14.7), (-10.1, 14.7), (-10.0, 7.0), (-14.6, 6.9),
            (-14.5, -8.6), (-9.8, -8.5), (-9.8, -16.3), (-7.6, -16.3), (-7.3, -52.6), (-28.6, -52.7),
            (-28.5, -67.7), (-8.3, -67.7), (-3.7, -66.7), (14.2, -66.5), (13.7, -0.6), (13.3, 65.5)]
    outline = [s.ring([(a, o) for o, a in west]), s.ring([(a, o) for o, a in east])]

    def box(o0, o1, a0, a1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # West wing (collection), with a row of gabled skylights along its roof.
    box(-88.2, -72.0, -52.7, 51.1, 0, 13.5)
    box(-85.0, -75.0, -50.0, -23.0, 13.5, 15.0, 1.5, 'gabled')
    box(-85.0, -75.0, 22.0, 63.0, 13.5, 15.0, 1.5, 'gabled')
    # Its entrance: stone flanking blocks and the higher centre over the portal, facing the fountain.
    box(-88.2, -67.0, -22.1, 20.6, 0, 15.0)
    box(-88.2, -68.7, -5.9, 4.4, 0, 16.5)
    # North wing; its middle and east part has a flat roof with plant on it.
    box(-72.0, -10.1, 51.1, 66.0, 0, 13.5)
    box(-88.2, -72.0, 51.1, 66.0, 0, 13.5)
    box(-56.0, -14.0, 53.5, 63.5, 13.5, 15.0)
    # The passage through the north wing on the court's axis, under the bridge block that carries the Aurora.
    box(-50.8, -46.0, 51.1, 66.0, 0, 16.0)
    box(-34.0, -28.7, 51.1, 66.0, 0, 16.0)
    box(-46.0, -34.0, 51.1, 66.0, 6.0, 16.0)
    # East wing (exhibitions): the Robert-Schumann-Saal in its north part, the galleries south of the rotunda,
    # each under a long glazed roof strip on the east side.
    box(-10.1, 13.6, 14.7, 66.0, 0, 14.0)
    box(-9.8, 13.8, -52.6, -8.5, 0, 13.5)
    box(-8.0, 13.6, 7.0, 14.7, 0, 13.5)
    box(4.0, 11.0, 17.0, 63.0, 14.0, 15.0, 1.0, 'gabled')
    box(4.0, 11.0, -50.0, -11.0, 13.5, 14.5, 1.0, 'gabled')
    # The ARTIBUS portal block, facing the fountain, and Ungers's rotunda behind it.
    box(-14.6, 13.8, -8.6, 7.0, 0, 15.5)
    p.append(part(s.circle(1.0, 1.0, 9.5), 0, 19.0))
    p.append(part(s.circle(1.0, 1.0, 9.5), 19.0, 21.5, 2.5, 'cone'))
    # The two corner pavilions at the south ends of the wings, taller than the wings.
    box(-88.2, -50.6, -67.9, -52.7, 0, 16.0)
    box(-28.6, 14.2, -67.7, -52.6, 0, 16.0)
    # The library wing running south from the south-west corner, lower.
    box(-77.5, -63.4, -91.7, -67.9, 0, 8.0)
    box(-81.6, -68.3, -99.9, -91.0, 0, 8.0)

    # Its mark: the ARTIBUS portal, three tall bays under a deep stone top, between the brick wings.
    mark = ['...#####...',
            '..#######..',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Seen from the south, across the court and the fountain to the north wing and its passage.
    return {'o': outline, 'p': p, 'v': 0, 'g': mark}
