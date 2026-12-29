"""National Museum of Marine Science and Technology, Badouzi, Keelung (J.M. Lin Architect; opened 2014).

The main exhibition building, a former power station: a line of high blocks against the hill with terraces running along the
glazed south side, the dark five-storey boiler house standing forward in the middle, and a glazed prow at the west
end; on the sea road below it the low education centre and the two-part administration building with sloping roofs.
From the architect's elevations and plan, which carry a scale, and photographs from the road and from the hill to the
south-east (archdaily.com/358550), with Esri's satellite picture for the plan. Heights of the main blocks (23 to 38.5 m) are read off
the elevations; those of the boiler house, the north service block and the two low buildings are estimates from the night view
from the hill. The satellite picture leans, so the plan was moved to agree with OpenStreetMap's outline. The
theatre, the triangular collections building to the north-west and the covered footbridges are not drawn.
`along` runs east, `out` runs south to the road.
"""


def draw(h):
    s = h.site(90, 25.14055556, 121.79861111)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, 'skillion' if roof else '')
        q[5] = down
        p.append(q)

    # The west hall: its lower end, the main block and the stair block.
    add(-84, -77, -42, -22, 0, 23.3)
    add(-77, -22.5, -47, -13.5, 0, 32.0)
    add(-22.5, -10.7, -48, -27, 0, 37.0)
    add(-22.5, -10.7, -27, -13.5, 0, 32.0)
    # The middle, and the hall that runs forward from it.
    add(-10.7, 21, -47, -13.5, 0, 31.7)
    add(-15.4, 21, -13.5, 4.7, 0, 33.0)
    # The east hall, its high block and the slab at the end.
    add(21, 38.7, -47, -26.5, 0, 38.5)
    add(38.7, 56, -47, -26.5, 0, 32.6)
    add(21, 58, -26.5, -13.5, 0, 31.5)
    add(56, 66, -48, -35, 0, 35.7)
    # The terraces along the south side.
    for z in (14.6, 22.4):
        add(-66, -15.4, -13.5, -8, z, z + 1.4)
        add(21, 61, -13.5, -9.5, z, z + 1.4)
    # The boiler house, dark, with its lower eastern part.
    add(-14, 18.4, 4.7, 19.5, 0, 28.0)
    add(18.4, 34, 4.7, 19.5, 0, 22.5)
    # The service block behind.
    add(-73, -30, -60, -47, 0, 24.0)
    # The glazed prow at the west end.
    q = h.part(s.ring([(-107, -34), (-84, -36), (-84, -22), (-77, -22), (-77, -13.5), (-66, -13.5), (-88, -10.5)]), 0, 9.6, 3.6, 'skillion')
    q[5] = 100
    p.append(q)
    # The education centre, low beside the road.
    add(-50, -16, 19.5, 37, 0, 6.0)
    add(-59, 30, 39, 49, 0, 4.5)
    # The administration building: two long wings with roofs rising to the east.
    add(49, 113, -3, 14.4, 0, 10.0, 4.0, 270)
    add(64.5, 117, 14.8, 32.5, 0, 10.0, 4.0, 270)
    o = [s.ring([(-107, -34), (-84, -36), (-84, -42), (-77, -42), (-77, -47), (-73, -47), (-73, -60), (-30, -60), (-30, -47), (66, -48),
                 (66, -35), (58, -35), (58, -13.5), (21, -13.5), (21, 4.7), (34, 4.7), (34, 19.5), (-14, 19.5), (-15.4, -13.5),
                 (-66, -13.5), (-88, -10.5)]),
         s.ring([(-50, 19.5), (-16, 19.5), (-16, 39), (30, 39), (30, 49), (-59, 49), (-59, 39), (-50, 39)]),
         s.ring([(49, -3), (113, -3), (113, 14.8), (117, 14.8), (117, 32.5), (64.5, 32.5), (64.5, 14.4), (49, 14.4)])]
    mark = ['......##...',
            '..##..##..#',
            '.##########',
            '.##########',
            '.###...####',
            '.###.#.####',
            '.###...####',
            '####.#.####',
            '####...####']
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
