"""KINDL Centre for Contemporary Art, Am Sudhaus 3, Neukoelln: the former Berliner Kindl brewery's brewhouse, tower,
boiler house and machine house (Hans Claus and Richard Schepke, 1926 to 1930; the brewhouse rebuilt after the war by
Gerhard Fritsche; converted 2011 to 2016, with a new stair of glass and exposed concrete on the east side).

Sources: OpenStreetMap's building relation 7342954 (outline way 49707009 "Kindl - Zentrum fuer zeitgenoessische Kunst",
with fourteen parts and heights) and the staircase ways 727049294 to 727049297. These fit the Esri World Imagery aerial
to about 1 m, so the parts keep OSM's outlines. Photographs seen: Wikimedia Commons "Kindl - Zentrum fuer
zeitgenoessische Kunst 01" (from the south-west: chimney, boiler house, tower), "... 03" (from the south-east:
brewhouse, the machine house's sawtooth roof, the white stair tower), "Berlin Neukoelln Sudhausturm Wasserturm Kindl
Brauerei", "Artfair-berlin-arttower-timeguards" (the tower from the south, arch at its foot), "...-1395" and "-1396"
(the arch), and the brewhouse interior; the KINDL venue dossier's ground plan (visitberlin convention PDF), which places
the boiler house west of the tower, the machine house north of the brewhouse and the chimney north-west of the boiler
house. Published: the tower 38 m (KINDL history page); the boiler house about 20 m high and wide (KINDL); the
brewhouse hall 32 by 18 m and the machine house 23 by 18 m (dossier). OSM's heights, taken over: tower 38 m and its
north step 32 m, chimney 39 m, boiler house 21 m with a glazed lantern to 24 m, brewhouse a lean-to roof from 15 m at
the south front to 19 m with a glazed lantern, its four steel vent stacks 21 m, the machine house 21 m, the low
north-west wings 12, 9 and 5 m. Estimated: the machine house's sawtooth (six teeth over 19 m walls, seen on the aerial
and in the photograph from the south-east), the 13 m link between boiler house and machine house, the 21 m west strip of
the machine house, the stair tower 18 m with its upper flight cantilevered north, the glass foyer along the brewhouse's
east side 5 m, the tower's crown band.

Frame: h.site(78.4) at the pin, which stands on the brewhouse roof: `along` runs east along the brewhouse's south
front (bearing 78.4), `out` runs south-south-east, square to it, in metres. The south fronts of the brewhouse and the
tower are at out = 16.3.
"""

BEARING = 78.4

# (along, out) corners of OSM's parts in the frame.
SUDHAUS = [(-25.3, -3.4), (4.2, -3.5), (4.0, 16.2), (-25.3, 16.3)]                     # way 501685336
LANTERN_S = [(-22.2, 4.8), (-1.8, 4.8), (-1.8, 9.7), (-22.2, 9.7)]                      # 501685329
STACKS = [(-2.5, 11.6), (-2.6, 2.1), (-15.8, 11.9), (-15.8, 2.4)]                      # 501685325..328
TOWER = [(-34.4, 5.4), (-25.3, 5.3), (-25.3, 16.3), (-35.3, 16.3), (-35.3, 8.8), (-34.2, 8.8)]   # 501685331
TOWER_STEP = [(-34.4, -3.7), (-25.4, -3.7), (-25.3, 5.3), (-34.4, 5.4)]                # 244360816
KESSEL = [(-54.2, -15.4), (-52.6, -15.4), (-52.6, -14.9), (-33.6, -14.9), (-33.6, -10.8), (-34.4, -10.8),
          (-34.4, 8.8), (-51.2, 8.9), (-51.2, 9.5), (-52.5, 9.5), (-52.6, -3.8), (-54.1, -3.8)]   # 501685333, less the link
LINK = [(-34.4, -10.8), (-27.8, -10.8), (-27.9, -3.7), (-34.4, -3.7)]                  # part of 501685333
LANTERN_K = [(-46.1, -10.3), (-40.6, -10.3), (-40.6, 4.9), (-46.1, 4.9)]               # 501685330
CHIMNEY = (-49.0, -19.0)                                                                # 244360815
MASCHINEN = [(-27.7, -18.8), (-21.3, -18.7), (-21.3, -23.8), (4.1, -23.8), (4.2, -3.5), (-25.3, -3.4),
             (-25.4, -3.7), (-27.9, -3.7)]                                              # 501685337
WEST_STRIP = (-27.7, -21.3, -18.8, -3.7)
SAW = (-19.5, 4.0, -22.7, -9.5)          # along0, along1, out0 (north), out1 (south): six teeth
LOW = [  # the north-west wings: corners, top
    ([(-53.9, -23.4), (-45.9, -23.3), (-45.6, -14.9), (-52.6, -14.8), (-52.6, -15.4), (-53.9, -15.4)], 5.0),   # 501685332
    ([(-53.9, -29.3), (-52.6, -29.3), (-52.6, -30.2), (-41.0, -30.1), (-40.8, -14.9), (-45.6, -14.9),
      (-45.9, -23.3), (-53.9, -23.4)], 12.0),                                                                    # 501685334
    ([(-41.0, -30.1), (-27.7, -30.2), (-27.7, -18.8), (-27.8, -10.8), (-33.6, -10.8), (-33.6, -14.9),
      (-40.8, -14.9)], 9.0),                                                                                     # 501685335
]
FOYER = [(4.2, -7.1), (7.6, -7.0), (4.4, 16.3), (4.0, 16.2)]                            # 727049294
STAIR = [(4.2, -14.2), (7.6, -14.1), (7.6, -7.0), (4.2, -7.1)]                          # 727049296
STAIR_TOP = [(3.5, -26.8), (4.3, -26.8), (7.6, -14.1), (4.2, -14.2), (4.1, -23.8)]      # 727049295
OUTLINE = [(-53.9, -29.3), (-52.6, -29.3), (-52.6, -30.2), (-27.7, -30.2), (-27.7, -18.8), (-21.3, -18.7),
           (-21.3, -23.8), (4.1, -23.8), (3.5, -26.8), (4.3, -26.8), (7.6, -14.1), (7.6, -7.0), (4.4, 16.3),
           (-35.3, 16.3), (-35.3, 8.8), (-51.2, 8.9), (-51.2, 9.5), (-52.5, 9.5), (-52.6, -3.8), (-54.1, -3.8),
           (-54.2, -15.4), (-53.9, -15.4)]


def draw(h):
    s = h.site(BEARING)
    part = h.part
    south = (BEARING + 90) % 360
    p = []
    # The brewhouse: walls to 15 m at the south front, the lean-to roof rising to 19 m at the back, the glazed lantern
    # over the kettle hall, and the four steel vent stacks.
    p.append([[s.ring(SUDHAUS)], 0, 19.0, 4.0, 'skillion', south, 0])
    p.append(part(s.ring(LANTERN_S), 16.0, 19.0, 3.0, 'hipped'))
    for a, o in STACKS:
        p.append(part(s.circle(a, o, 0.65, 12), 14.0, 21.0))
    # The tower: the shaft, the crown band that stands out a little at the top, and the lower step behind it.
    p.append(part(s.ring(TOWER), 0, 36.6))
    p.append(part(s.box(-35.6, -25.0, 5.1, 16.6), 36.6, 38.0))
    p.append(part(s.ring(TOWER_STEP), 0, 32.0))
    # The boiler house, its glazed ridge lantern, and the link to the machine house.
    p.append(part(s.ring(KESSEL), 0, 21.0))
    p.append(part(s.ring(LANTERN_K), 21.0, 24.0, 2.0, 'hipped'))
    p.append(part(s.ring(LINK), 0, 13.0))
    # The chimney: a brick shaft, slightly narrower above.
    a, o = CHIMNEY
    p.append(part(s.circle(a, o, 2.5, 20), 0, 20.0))
    p.append(part(s.circle(a, o, 2.2, 20), 20.0, 39.0))
    # The low north-west wings.
    for ring, top in LOW:
        p.append(part(s.ring(ring), 0, top))
    # The machine house: walls to 19 m, its west strip to 21 m, and six sawtooth teeth, glazed to the north.
    p.append(part(s.ring(MASCHINEN), 0, 19.0))
    a0, a1, o0, o1 = WEST_STRIP
    p.append(part(s.box(a0, a1, o0, o1), 19.0, 21.0))
    a0, a1, o0, o1 = SAW
    n = 6
    for i in range(n):
        t0, t1 = o0 + (o1 - o0) * i / n, o0 + (o1 - o0) * (i + 1) / n
        p.append([[s.box(a0, a1, t0, t1)], 19.0, 21.0, 2.0, 'skillion', south, 0])
    # The 2016 additions on the east side: the glass foyer along the brewhouse, the stair tower, its upper flight.
    p.append(part(s.ring(FOYER), 0, 5.0))
    p.append(part(s.ring(STAIR), 0, 18.0))
    p.append(part(s.ring(STAIR_TOP), 14.5, 18.0))
    # Its mark: the forecourt view, the tower with its crown and pointed arch between the boiler house and the
    # brewhouse, the chimney behind on the left.
    mark = ['...#####...',
            '.#..###....',
            '.#..###....',
            '.#..###....',
            '.#..###....',
            '#######....',
            '###########',
            '###########',
            '###########',
            '#####.#####',
            '####...####']
    # Seen from the forecourt to the south, looking north-north-west at the south fronts.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': round((BEARING + 270) % 360, 1), 'g': mark}
