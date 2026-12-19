"""Harry Ransom Center, 300 West 21st Street, University of Texas at Austin (opened 1972, Brutalist; first and second
floors renovated by Lake|Flato Architects, 2001 to 2003, with etched glass walls on the 21st Street side).

A square travertine-clad box of seven storeys above ground. The two lowest storeys are set back behind a colonnade
of square piers. Over them runs a band of close vertical fins (the third floor), then a nearly windowless wall
divided into bays by narrow recessed slits, then a heavy projecting cornice in segments. The entrance faces south
across a tree-shaded plaza to 21st Street. Lake|Flato's renovation filled two bays of the colonnade on that side
with two-storey glass walls, one on each side of the entrance.

Sources: OpenStreetMap way 172047175 "Harry Ransom Center" (City of Austin import, height 32 m, but its outline is
about 58 by 64 m and reaches some 4 m north and 6 m south of the roof on the Esri World Imagery aerial, while the
neighbouring campus buildings fit that aerial to a metre or two). The footprint here is taken from the aerial
instead: the roof, cornice to cornice, measures about 54 by 54 m and is turned about 4.6 degrees from north, as the
mapped outline is. A Penn State thesis (Lombardi, 2007) gives seven storeys above grade and a basement; Lake|Flato
give 40,000 sq ft for the two renovated floors, about 1,860 m2 a floor, which fits a core of about 43 m square inside
the colonnade. Photographs seen: Wikimedia Commons "Harry ransom center 2012" (the whole box from a corner),
"University of Texas at Austin August 2019 02" and "03" (the south front through the oaks), and "Harry Ransom
Center - University of Texas at Austin - DSC08415" (the colonnade, glass wall and entrance). Published: seven storeys,
32 m (OpenStreetMap's height). Estimated from the corner photograph, scaled to 32 m: the colonnade 9 m high, the fin
band 9 to 12.5 m, the cornice from 28.5 m and about 1.2 m proud of the wall. Estimated: the piers (six bays a side,
8.5 m apart), the depth of the colonnade (about 4.5 m), the glass bays (the second and fifth bays of the south front,
from the two street photographs), and the three rooftop plant boxes (sized from the aerial, height guessed).

Frame: h.site(94.6) at 30.284356, -97.741225, the middle of the roof: `along` runs east along 21st Street, `out`
runs south toward it, in metres.
"""

LAT, LON = 30.284356, -97.741225
BEARING = 94.6

CORNICE = 27.2      # half width of the cornice, from the aerial (54.4 m)
WALL = 26.0         # half width of the travertine wall
FINS = 26.4         # the fin band stands a little proud of the wall
PIER = 25.5         # pier centres
CORE = 21.0         # the enclosed ground and second floors behind the colonnade
SOFFIT, FIN_TOP, CORNICE_BASE, TOP = 9.0, 12.5, 28.5, 32.0


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    # Ground and second floors, set back behind the piers.
    p.append(part(s.box(-CORE, CORE, -CORE, CORE), 0, SOFFIT))
    # Lake|Flato's two-storey glass walls in the second and fifth bays of the south front, flush with the piers.
    for a0, a1 in ((-17.0, -8.5), (8.5, 17.0)):
        p.append(part(s.box(a0, a1, CORE, PIER + 0.6), 0, SOFFIT))
    # The colonnade: square piers, six bays a side.
    xs = [-25.5, -17.0, -8.5, 0.0, 8.5, 17.0, 25.5]
    piers = {(x, y) for x in xs for y in (-PIER, PIER)} | {(x, y) for x in (-PIER, PIER) for y in xs}
    for a, o in sorted(piers):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 0, SOFFIT))
    # The fin band (third floor), the wall above it, and the projecting cornice.
    p.append(part(s.box(-FINS, FINS, -FINS, FINS), SOFFIT, FIN_TOP))
    p.append(part(s.box(-WALL, WALL, -WALL, WALL), FIN_TOP, CORNICE_BASE))
    p.append(part(s.box(-CORNICE, CORNICE, -CORNICE, CORNICE), CORNICE_BASE, TOP))
    # Plant boxes on the roof, placed from the aerial.
    for a0, a1, o0, o1 in ((-17.2, -3.6, -19.9, -12.7), (8.8, 23.2, 3.2, 5.9), (4.7, 10.1, -6.1, -2.1)):
        p.append(part(s.box(a0, a1, o0, o1), TOP, TOP + 2.5))
    o = [s.box(-CORNICE, CORNICE, -CORNICE, CORNICE)]
    # Its mark: the box with its cornice, the slits, the fin band and the piers.
    mark = ['###########',
            '.##.###.##.',
            '.##.###.##.',
            '.##.###.##.',
            '.##.###.##.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#..#.#..#.',
            '.#..#.#..#.']
    # Seen from the south-east, looking north-west at the 21st Street front and the east side.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
