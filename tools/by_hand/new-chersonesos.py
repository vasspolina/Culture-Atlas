"""New Chersonesos (Novy Khersones), Sevastopol: the Museum of Crimea and Novorossiya, the building the record's pin
stands on (Drevnyaya street 24; built 2022 to 2024 inside the museum and temple complex next to the Tauric Chersonese
site, opened July 2024). The complex has some thirty buildings; this record's pin falls within 5 m of the middle of
this one, which OpenStreetMap names "Музей Крыма и Новороссии" (way 1309045400), so it alone is drawn.

A long block in pale stone under red tiled roofs, facing west-north-west onto the complex's square and fountain: a
middle pavilion and two end pavilions with pediments, joined by two lower wings. Every pavilion has a ground storey
that stands forward as a portico with a railed terrace on its roof, and an upper storey set back behind it. The
wings have an open portico of three bays under a lean-to tiled roof, and an upper storey set back in the same way.

Sources, and what each supports:
- The facade makers' project page for this museum (sretenskie.ru/muzey-kryma-i-novorossii-fasad): a straight-on
  elevation drawing of the whole front, and photographs of the front, a wing, the side gables and one end. From
  these: the three pediments, the openings and columns, the terraces, the low arcade at each end, the steps.
- Photo reports captioned as this museum (pravoslavie.ru/161882.html, crimea-eparhia.ru/162366.html): the same front.
- Two photographs from above the square's south end (Sputnik, on ru.gw2ru.com, captioned with the complex only) and
  one from the west (author.today/post/567393, whose text names the museum): the roofs, the side gables, the chimneys.
  They are this building by the griffin pediment, the fountain in front and the order of the pavilions.
- OpenStreetMap: the outline, to which the low arcades at the two ends are added. Esri World
  Imagery, zoom 19: the roof plan (three pavilions with crossing ridges, wings with one ridge along them, lower
  roofs and flat terraces at the rear), read to within 2 or 3 m.

Measured: the widths along the front come from the elevation drawing, set to the mapped width of the middle pavilion
(23.8 m); the pavilions and wings then add up to 109.6 m against 109.3 m mapped. The heights are scaled from the same
drawing, plus 0.9 m for the steps, and agree with people in the photographs: terraces 9.1 m, wing eaves 14.4 and
ridges 17.1, pavilion eaves 16.1, pediments 18.9 at the ends and 19.9 in the middle.
Estimated: the depths of the porticos (3 to 5 m), the chimney heights, and everything on the rear (east) side, which
no photograph seen shows: the heights of its flat terraces and lower roofs, and the fall of the ground there, which
is not drawn. Published floor areas: 11,619 sq m (the facade makers), about 12,000 sq m (Ruinformer, 2024).

`along` runs north-north-east (bearing 20.6) up the length of the building from its south-east corner; `out` runs
east-south-east, so the east side is at out = 0 and the front to the square at out = -35 (-38.5 at the middle
pavilion). The pin is on the building.
"""

FLOOR, BEAM, DECK = 0.9, 7.2, 9.1    # the portico floor, the underside of its beam, the terrace on top
FRONT, REAR = 291, 111               # bearings a lean-to roof falls toward


def draw(h):
    s = h.site(20.6, 44.6062192, 33.4913936)
    outline = s.ring([(0, 0), (43.6, -0.2), (43.6, 4.8), (66.4, 4.7), (66.4, 0.1), (109.3, -0.1), (109.3, -7.5),
                      (114.2, -7.5), (114.2, -25), (109.2, -25), (109.1, -34.5), (65.4, -34.3), (65.4, -38.6),
                      (42.6, -38.5), (42.6, -35.1), (-0.2, -34.9), (-0.1, -25), (-5, -25), (-5, -7.5), (0, -7.5)])
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None, across=0):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, falls, across])

    def pier(a, o, half=0.8):
        box(a - half, a + half, o, o + 1.6, FLOOR, BEAM)

    def column(a, o):
        box(a - 0.45, a + 0.45, o + 0.3, o + 1.2, FLOOR, BEAM)

    # the middle pavilion: ground storey behind the portico, floor, beam and terrace
    box(42.6, 66.4, -34, 0, 0, DECK)
    box(42.6, 66.4, -38.5, -34, 0, FLOOR)
    box(42.6, 66.4, -38.5, -34, BEAM, DECK)
    for a in (43.4, 49.2, 59.8, 65.6):
        pier(a, -38.5)
    for a in (50.8, 53.1, 55.9, 58.2):
        column(a, -38.5)
    box(44.2, 48.4, -38.3, -37.3, FLOOR, BEAM)      # the solid bays with the ship reliefs
    box(60.6, 64.8, -38.3, -37.3, FLOOR, BEAM)
    # its upper storey: the front-to-back ridge with the griffin pediment, and the gables to the sides
    box(42.6, 66.4, -35.5, 0, DECK, 19.9, 3.8, 'gabled')
    box(42.6, 66.4, -30, -7, DECK, 19.9, 3.8, 'gabled', None, 0)
    box(43.6, 66.4, 0, 4.8, 0, DECK)                # rear terrace

    # the end pavilions, one the mirror of the other
    for x in (lambda a: a, lambda a: 109.2 - a):
        def span(a0, a1, *rest):
            lo, hi = sorted((x(a0), x(a1)))
            box(lo, hi, *rest)
        span(0, 17.3, -30.5, -4.5, 0, DECK)
        span(0, 17.3, -35, -30.5, 0, FLOOR)
        span(0, 17.3, -35, -30.5, BEAM, DECK)
        for a in (0.8, 6.1, 11.5, 16.6):
            pier(x(a), -35)
        for a in (2, 4.7, 12.7, 15.4):
            column(x(a), -35)
        span(6.9, 10.7, -34.8, -33.8, FLOOR, BEAM)  # the solid middle bay
        span(0, 17.3, -32, -4.5, DECK, 18.9, 2.8, 'gabled')
        span(0, 17.3, -27, -9, DECK, 18.9, 2.8, 'gabled', None, 1)
        span(0, 17.3, -4.5, 0, 0, DECK)             # rear terrace
        span(-5, 0, -25, -7.5, 0, DECK)             # the low arcade at the end, with its terrace

        # the wing beside it: ground storey, portico and lean-to roof, upper storey, rear
        span(17.3, 42.6, -28.8, -7.5, 0, 14.4)
        span(17.3, 42.6, -33.5, -28.8, 0, FLOOR)
        span(17.3, 42.6, -33.5, -28.8, BEAM, 9.6, 1.4, 'skillion', FRONT)
        for a in (24.5, 35.9):
            pier(x(a), -33.5)
        for a in (18, 23.1, 25.9, 34.6, 37.4, 41.9):
            column(x(a), -33.5)
        span(17.3, 42.6, -28.8, -7.5, 14.4, 17.1, 2.7, 'gabled')
        span(24, 34.6, -7.5, -1, 0, 14.4, 1.6, 'skillion', REAR)
        span(17.3, 24, -7.5, -1, 0, 11)
        span(34.6, 42.6, -7.5, -1, 0, 11)
    # chimneys
    for a0, a1, o0, o1, top in ((40, 42, -23, -21, 19.5), (40, 42, -15.5, -10, 19.5), (67, 69, -23, -21, 19.5),
                                (67, 69, -16.5, -11, 19.5), (14, 16, -17.5, -15.5, 20.5), (93, 95, -19.5, -17.5, 20.5)):
        box(a0, a1, o0, o1, 14, top)

    g = [
        '.....#.....',
        '....###....',
        '.#.#####.#.',
        '###########',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 111, 'g': g}
