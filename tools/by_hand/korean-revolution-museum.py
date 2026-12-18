"""Korean Revolution Museum, Mansu Hill, Pyongyang (opened on the hill in April 1972; a floor added 2011 to 2012,
renovated again by 2017; architect not published).

The long flat-roofed block behind the Mansudae Grand Monument: the statues stand in front of the middle of its
east-south-east wall, which carries the mosaic of Mount Paektu, with a colonnade of square piers on either side.
OpenStreetMap maps it as three flat blocks (assets/buildings/korean-revolution-museum.json): the outline is right and is
kept, checked against an aerial photograph (Esri World Imagery), where the stepped terraces, the green roof of the added
floor and the three roof lanterns can be seen. Sources for the elevation: Wikimedia Commons photographs of the front,
two from before 2012 (square on, and along the facade from the south stair) and three from 2012 to 2017 (square on
behind the statues, and the south end seen past the flanking sculpture group).

Published: the mosaic, 70 m long and 12.85 m high. From the map: the facade 180 m long, the building about 95 m deep,
the added floor 105 by 42 m; its 28.8 m and the 22.4 m of the tier under it are OpenStreetMap's own figures, and agree
with the photographs measured against the mosaic. Estimated from the photographs: the old cornice at 18 m, the
intermediate terrace, the piers (their number and spacing; whether all of them survived the renovation could not be
seen, the bay next to the mosaic is now a solid panel), the lanterns, the roof pitch.

`along` runs north-north-east with the mosaic wall; `out` runs east-south-east, to the statues. The wall is at out = 47.
"""
import json
from pathlib import Path


def draw(h):
    s = h.site(13.0)
    part = h.part
    mapped = json.load(open(Path(__file__).resolve().parent.parent.parent / 'assets' / 'buildings' / (h.id + '.json'), encoding='utf-8'))
    tall, low, body = mapped['p'][0][0][0], mapped['p'][1][0][0], mapped['p'][2][0][0]
    FRONT, WALL, CORNICE = 47.2, 45.0, 18.0
    A0, A1 = -98.9, 80.5          # the ends of the facade
    M0, M1 = -40.0, 34.0          # the solid middle that carries the mosaic (70 m, and its frame)

    # The body, to the old cornice; its front wall pulled 2.2 m back, behind the piers.
    ring = []
    for q in body[:-1]:
        a, o = s.of(q)
        ring.append((a, min(o, WALL)))
    p = [part(s.ring(ring), 0, CORNICE)]
    # The low wing at the south end.
    p.append([[low], 0, 6.4, 0, '', None, 0])
    # The mosaic wall, flush with the faces of the piers, and the cornice running the whole front over them.
    p.append(part(s.box(M0, M1, WALL - 2, FRONT), 0, CORNICE))
    p.append(part(s.box(A0, A1, WALL - 2, FRONT), 15.4, CORNICE))
    # The piers: square, standing free of the wall, 14 to the south of the mosaic and 10 to the north.
    def piers(a0, a1, n):
        step = (a1 - a0) / n
        for i in range(n):
            a = a0 + step * (i + 0.5)
            p.append(part(s.box(a - 0.9, a + 0.9, FRONT - 1.8, FRONT), 0, 15.4))
    piers(A0, M0, 14)
    piers(M1, A1, 10)
    # The floor added in 2012, stepping back from the front in terraces to the green roof.
    t = [s.of(q) for q in tall[:-1]]
    ta0, ta1 = min(a for a, o in t), max(a for a, o in t)
    to0, to1 = min(o for a, o in t), max(o for a, o in t)
    p.append(part(s.box(ta0 - 6, ta1 + 6, to0, 41.0), CORNICE, 22.4))
    p.append(part(s.box(ta0 - 3, ta1 + 3, to0, 36.0), 22.4, 25.6))
    p.append([[tall], 25.6, 28.8, 1.6, 'hipped', None, 0])
    # Three roof lanterns: two at the north end, one at the south.
    for a, o in ((75.0, -10.5), (73.5, 33.0), (-78.0, 28.0)):
        p.append(part(s.box(a - 5.5, a + 5.5, o - 5.5, o + 5.5), CORNICE, 21.0))
    # Its mark: the flat front, the terraces above, piers either side of the mountain.
    mark = ['..#######..',
            '###########',
            '#.#.....#.#',
            '#.#..#..#.#',
            '#.#.#.#.#.#',
            '#.##...##.#',
            '###########']
    # Seen from the monument's square, looking west-north-west at the mosaic wall.
    return {'o': mapped['o'], 'p': p, 'v': 283, 'g': mark}
