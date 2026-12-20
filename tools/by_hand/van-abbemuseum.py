"""Van Abbemuseum, Bilderdijklaan 10, Eindhoven (A.J. Kropholler, 1936; extension Abel Cahen, 2003).

From photographs on Wikimedia Commons: the front of the old building with its clock tower ("507030 Van Abbemuseum
Eindhoven.jpg", the RCE views "Exterieur OVERZICHT VOORGEVEL, RECHTER ZIJGEVEL ... 20286428"), and the slate extension
from across the pond and the Dommel ("Van Abbemuseum.jpg", "Eindhoven, het Van Abbemuseum IMG 8587", "Van Abbemuseum
new building from the east", "Zicht op de achtergevel van de nieuwbouw ... 20536863", "VanAbbe Entree nieuwbouw03"),
and the footprint OpenStreetMap maps (relation 3621498, from the Dutch BAG; the clock tower is its own part there).
Published (Dutch Wikipedia): the extension's slate-clad tower is 26 m high, five floors. The rest is estimated from
the photographs, scaled from the clock tower's mapped width (4.8 m): the old front's cornice about 8 m, the brick
frontispiece over the entrance about 11.5 m, the clock tower about 17.5 m with a small spire to about 20 m; the
extension's main box about 20 m, its upper floors overhanging a recessed ground floor about 7 m high on the Dommel
side; the low slate link round the tower's foot about 7 m; the long wing towards Stratumsedijk about 16 m.

The old building fronts Bilderdijklaan to the south-southwest; the extension lies behind it, its box and leaning
tower on the water to the north, its long wing turned 45 degrees towards Stratumsedijk to the east. Frame `s` sits on
the old front's west corner: `along` runs along the front (bearing 117.6), `out` towards the street, so the building
lies at negative out. Frame `t` sits on the box's northwest corner, square to the box and its tower (bearing 110.4):
`out` runs south from the box's north face to the tower's south face (0 to 49 m). The mapped outline is right and
is kept; the pin falls on the long east wing, about 60 m east of the old front.
"""


def draw(h):
    part = h.part
    s = h.site(117.6, 51.434481, 5.481575)
    t = h.site(110.4, 51.435059, 5.482149)
    p = []
    # The 1936 building: closed brick halls lit from above, low hipped roofs over the skylit halls.
    p.append(part(s.ring([(0, 0), (40.2, 0), (40.2, -32.5), (14.7, -35.7), (0, -35.7)]), 0, 8.0))
    p.append(part(s.box(1.0, 39.2, -13.5, -1.0), 8.0, 10.0, 2.0, 'hipped'))
    p.append(part(s.box(1.0, 39.2, -33.5, -15.0), 8.0, 10.5, 2.5, 'hipped'))
    p.append(part(s.ring([(-3.6, -20.1), (0, -20.1), (0, -28.1), (-3.6, -28.1)]), 0, 5.0))
    p.append(part(s.ring([(0, -35.7), (14.7, -35.7), (14.2, -39.6), (10.2, -39.1), (0, -39.1)]), 0, 6.0))
    # The frontispiece over the arched entrance, and the clock tower on it with its small spire.
    p.append(part(s.box(16.8, 25.8, -10.0, 0), 0, 11.5))
    p.append(part(s.box(18.9, 23.7, -8.7, -3.8), 11.5, 17.5))
    p.append(part(s.box(19.6, 23.0, -8.0, -4.5), 17.5, 20.0, 2.5, 'pyramidal'))
    # The 2003 extension. The box on the water: a recessed ground floor under overhanging upper floors.
    p.append(part(t.box(0, 34.9, 5.0, 30.0), 0, 7.0))
    p.append(part(t.box(0, 34.9, 0, 30.0), 7.0, 20.0))
    # The leaning tower south of the box: narrow at its foot, widening as it rises, glazed at the top.
    p.append(part(t.box(18.0, 34.9, 31.0, 44.0), 0, 7.0))
    for i, (o1, a0, a1) in enumerate(((45.0, 17.0, 35.5), (46.0, 16.0, 36.0), (47.0, 15.0, 36.5), (48.0, 14.0, 37.0))):
        p.append(part(t.box(a0, a1, 30.5, o1), 7.0 + i * 4.5, 11.5 + i * 4.5))
    p.append(part(t.box(14.0, 37.0, 30.5, 48.0), 25.0, 26.0))
    # The glazed slot between box and tower, and the low slate link at the tower's foot.
    p.append(part(t.box(24.0, 34.9, 30.0, 31.0), 0, 20.0))
    p.append(part(t.box(0, 18.0, 30.0, 36.7), 0, 8.0))
    p.append(part(s.ring([(40.2, -14.6), (57.0, -14.6), (69.7, -27.5), (62.5, -33.3), (46.4, -31.3), (40.2, -32.5)]), 0, 7.0))
    # The long wing turned towards Stratumsedijk (its small light court is left in the outline only).
    p.append(part(s.ring([(62.5, -33.3), (73.9, -44.9), (63.4, -55.2), (82.3, -74.3), (84.1, -72.6), (99.8, -87.7),
                          (107.2, -79.6), (115.5, -70.8), (102.6, -58.2), (103.3, -57.4), (71.4, -25.8), (69.7, -27.5)]), 0, 16.0))
    # The ground the complex covers, as OpenStreetMap outlines it.
    outline = [(0, 0), (0, -20.1), (-3.6, -22.1), (-3.6, -26.0), (-0.1, -28.1), (0, -35.7), (14.7, -35.7), (14.2, -39.6),
               (10.2, -39.1), (5.5, -75.5), (40.1, -79.9), (46.4, -31.3), (62.5, -33.3), (73.9, -44.9), (63.4, -55.2),
               (82.3, -74.3), (84.1, -72.6), (99.8, -87.7), (107.2, -79.6), (106.5, -79.0), (107.7, -77.8), (108.2, -78.4),
               (115.5, -70.8), (102.6, -58.2), (103.3, -57.4), (71.4, -25.8), (69.7, -27.5), (57.0, -14.6), (40.2, -14.6),
               (40.2, 0)]
    court = [(100.6, -66.9), (95.6, -72.0), (90.7, -67.0), (95.6, -62.0)]
    o = [s.ring(outline), s.ring(court)]
    # Its mark: the brick front with the clock tower and its spire over the entrance.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '...#####...',
            '###########',
            '###########',
            '#####.#####',
            '#####.#####']
    # Seen from Bilderdijklaan: the camera looks north-northeast at the old front, the extension rising behind.
    return {'o': o, 'p': p, 'v': 28, 'g': mark}
