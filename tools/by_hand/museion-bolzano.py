"""Museion, Piazza Piero Siena 1, Bolzano (Krüger Schuberth Vandreike, opened 2008).

A long aluminium-clad box on the east bank of the Talvera, open at both ends: the west end looks over the river meadow to
the two KSV footbridges, the east end (the entrance) faces the old town. Each end is a glazed funnel. The glass stands
flush with the metal rim at the top and the sides and folds inwards in flat panes: two upright side panes and a sloping
upper pane that meet a small upright pane in the middle, set back above the door.

Sources. Published: 54 m long, 23 m wide, 25 m high (Wikipedia, Structurae). Measured: South Tyrol's laser surface and
terrain models (0.5 m, WCS of the Autonomous Province of Bolzano) show one level roof 25.1 m over the ground at the river
end, about 54.5 m long and 24 m wide, with nothing standing on it. OpenStreetMap's outline (way 112588888, 42 x 24 m) is
right in width and place on the north, south and west but stops short: the laser roof runs from about 24 m west to 31 m
east of its middle, and the box here follows the laser. Photographs on Wikimedia Commons: the river end
("BozenMuseionWestansicht", "Museion Bozen 1", "Museion Bolzano 4") and the entrance end ("Museion - Lato Via Dante (1)",
"BozenMuseionEingang"), which show the same funnel at both ends. Estimated from the first two photographs, to about a
metre: the funnel 4.5 m deep, its middle pane 10 m wide and 11 m high; the rim 0.8 m at the sides and 1.2 m at the top.
The small separate atelier house to the north and the bridges are not drawn.
`along` runs east, from the river end to the city end, from the middle of the mapped outline; `out` runs south.
"""


def draw(h):
    s = h.site(90, 46.497333, 11.348356)
    part = h.part
    A0, A1, W, H = -23.9, 30.6, 12.0, 25.0      # river end, city end, half width, height
    deep, mid, fold = 4.5, 5.0, 11.0            # the funnel: depth, half width and height of its middle pane
    rim, lip = 0.8, 1.2                         # the metal rim at the sides and at the top
    p = [part(s.box(A0 + deep, A1 - deep, -W, W), 0, H)]
    steps = 6
    for end, inward in ((A0, 1), (A1, -1)):
        back = end + inward * deep

        def around(t):
            """The building round the funnel, where the upper pane has come t of the way out (0: the middle pane, 1: the rim)."""
            a, o = end + inward * deep * (1 - t), mid + (W - rim - mid) * t
            return s.ring([(back, -W), (end, -W), (end, -W + rim), (a, -o), (a, o), (end, W - rim), (end, W), (back, W)])
        p.append(part(around(0), 0, fold))
        for k in range(steps):
            z0, z1 = (fold + (H - lip - fold) * n / steps for n in (k, k + 1))
            p.append(part(around((k + 0.5) / steps), round(z0, 2), round(z1, 2)))
        p.append(part(s.box(min(end, back), max(end, back), -W, W), H - lip, H))
    o = s.box(A0, A1, -W, W)
    # Its mark: the river end, the rim round the funnel, its folds running in to the middle pane.
    mark = ['###########',
            '##.......##',
            '#.#.....#.#',
            '#..#...#..#',
            '#...###...#',
            '#...#.#...#',
            '#...#.#...#',
            '#...#.#...#',
            '###########']
    # Seen from the river meadow: the camera looks east-north-east at the river end and the long south wall.
    return {'o': [o], 'p': p, 'v': 65, 'g': mark}
