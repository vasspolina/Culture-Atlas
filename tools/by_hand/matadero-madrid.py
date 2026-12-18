"""Matadero Madrid, the former municipal slaughterhouse and cattle market of Madrid (Luis Bellido, built 1911 to 1925;
an arts centre since 2006, the naves converted one by one by several architects).

The record is the arts centre, which fills a set of neo-Mudejar halls of brick and rubble stone around the Plaza
Matadero, so the whole group is drawn here, not one hall. Nothing was mapped for this id; the halls are placed from
the OpenStreetMap outlines of Naves 8 to 17 and the Casa del Lector (fetched with the OSM API) and divided after
satellite imagery (Esri World Imagery, zoom 18). The heights come from photographs on Wikimedia Commons: the plaza
front of Nave 11 seen square on, the park front of Naves 15 and 16 from Madrid Rio, and six views over the plaza from
the Ferris wheel of July 2014. No heights are published, so all are estimates. On the Nave 11 front, scaled by its
width of 27 m, the aisle walls stand about 5.5 m, the central gable cornice 13 m and the two pinnacles 14.8 m.
- Nave 17 (Central de Diseno, Intermediae, Cineteca) runs 260 m along the Paseo de la Chopera: a hall with a sawtooth
  roof about 8.5 m high, a taller tiled range along its street side (eaves 9 m, ridge 12 m) and higher blocks at
  both ends, the arched pavilion at the south-east end at about 14 m.
- Across the inner street, beside the plaza: the Casa del Lector (two basilica naves with a glazed hall between them),
  Naves 12, 11 and 10 (Naves Matadero, the theatres), each with a 15 m central nave raised over lower aisles. Concrete
  canopies cross the street to Nave 17.
- To the south-west, facing Madrid Rio: Naves 16 and 15, 95 by 50 m each, two tall 15 m naves alternating with three
  lower bays that carry shed dormers; their gables rise as pinnacled fronts on the park side.
- To the south-east: Naves 8 and 9, the former cold stores, plain flat blocks (about 15 and 13 m; their shadows fill
  the 13 m street beside them), and the Sala Taller.
The plaza itself and the temporary tents south of Nave 11 are not drawn.
`along` runs south-east, with Nave 17 and the Paseo de la Chopera, from the pin (in the Plaza Matadero); `out` runs
south-west, towards the river. Nave 17 lies at out = -80 to -40, the plaza front of Nave 11 at out = 32, and Naves 16
and 15 at out = 72 to 122.
"""


def draw(h):
    s = h.site(133.2, 40.3922, -3.6982)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # Nave 17, along the Paseo de la Chopera: the sawtooth hall, the tall tiled range on the street side, the end blocks.
    box(-49, 118, -75, -53, 8.5)
    box(-50, 118, -53, -40, 12.0, 3.0, 'gabled')
    box(-68, -50, -80, -40, 12.0, 3.0, 'hipped')
    box(-80, -68, -80, -55, 7.0)
    box(118, 128, -75, -40, 14.0, 3.5, 'gabled')
    box(128, 167, -72, -40, 9.0, 2.5, 'hipped')
    box(167, 182, -55, -40, 7.0)
    # The concrete canopies across the inner street.
    for a in (-48, 37, 75, 110):
        box(a, a + 5, -40, -22, 5.0, base=4.2)
    # Casa del Lector: low aisle, nave, glazed hall, nave; their gabled heads on the street; the entrance on the south-west.
    box(-77, -70, -17, 51, 6.0)
    box(-70, -52, -17, 51, 12.0, 3.0, 'gabled')
    box(-52, -37, -17, 51, 7.0)
    box(-37, -18, -17, 51, 12.0, 3.0, 'gabled')
    box(-70, -50, -22, -17, 11.0)
    box(-37, -18, -22, -17, 11.0)
    box(-77, -18, 51, 57, 4.5)
    # Nave 12 (the foyer), and the glazed link to Nave 11.
    box(25, 30, -17, 20, 5.5)
    box(30, 48, -17, 20, 10.5, 2.5, 'gabled')
    box(25, 52, -22, -17, 9.0)
    box(48, 66, -17, 24, 6.5)
    # Nave 11: the raised central nave between two aisles, and its plaza front with the two pinnacles.
    box(66, 72, -17, 32, 6.0)
    box(87, 93, -17, 32, 6.0)
    box(72, 87, -17, 32, 12.0, 3.0, 'gabled')
    box(76.4, 77.7, 30.5, 32, 14.8)
    box(80.9, 82.2, 30.5, 32, 14.8)
    box(77.7, 80.9, 30.5, 32, 13.0)
    box(66, 93, -22, -17, 9.0)
    box(93, 103, -17, 32, 6.5)
    # Nave 10: five cross-gabled bays, a gabled range on its south-east side, its head on the street.
    for o in (-17, -6, 5, 16, 27):
        box(103, 135, o, o + 11, 9.0, 2.5, 'gabled')
    box(135, 147, -17, 38, 10.0, 2.5, 'gabled')
    box(120, 147, -22, -17, 9.0)
    # Nave 8 and Nave 9, the cold stores, and the Sala Taller at the head of Nave 8.
    box(156, 190, -8, 63, 15.0)
    box(162, 190, -28, -8, 9.0, 3.0, 'hipped')
    box(156, 190, 68, 161, 13.0)
    # Naves 16 and 15 on Madrid Rio: low dormered bays and tall naves, each tall nave with its pinnacled front.
    for low, tall in (([(-57, -35), (-20, 0), (15, 38)], [(-35, -20), (0, 15)]),
                      ([(45, 66), (82, 102.5), (117.5, 141)], [(66, 82), (102.5, 117.5)])):
        for a0, a1 in low:
            box(a0, a1, 72, 122, 9.0, 3.0, 'gabled')
        for a0, a1 in tall:
            box(a0, a1, 72, 122, 12.5, 3.0, 'gabled')
            box(a0, a1, 120.5, 122, 13.5)
    # The annex at the north-west end of Nave 16.
    box(-83, -63, 72, 122, 6.0)

    outline = [s.ring([(-68, -40), (182, -40), (182, -55), (167, -55), (167, -70), (143, -70), (143, -72),
                       (128, -72), (128, -75), (-49, -75), (-49, -80), (-80, -80), (-80, -55), (-68, -55)]),
               s.box(-77, -18, -22, 57), s.box(25, 147, -22, 38), s.box(156, 190, -28, 63), s.box(156, 190, 68, 161),
               s.box(-83, 38, 72, 122), s.box(45, 141, 72, 122)]
    # Its mark: the plaza front of Nave 11, two pinnacles over the arched gable, stepped aisles, the door.
    mark = ['...#...#...',
            '...#####...',
            '.#.##.##.#.',
            '.##.#.#.##.',
            '.#########.',
            '###########',
            '#.#.....#.#',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '###########']
    # Seen from Madrid Rio, looking north-east over Naves 16 and 15 to the plaza fronts and Nave 17.
    return {'o': outline, 'p': p, 'v': 43, 'g': mark}
