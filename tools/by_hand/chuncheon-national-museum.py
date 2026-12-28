"""Chuncheon National Museum: a long stone-faced block with a round glass-roofed hall behind (2002), by Lim Chae-jin (encykorea.aks.ac.kr).

The outline of the main building is OpenStreetMap's; the round hall is completed from the satellite picture. The children's museum in
front, a second building under a pointed roof deck, is not on the map: its plan is measured on the same picture, taken while it was being
built. From an air view and two photographs of the front (Korea Tourism Organization). Heights are estimates from doors in those
photographs: the stone front 12 m above the entrance and 15.5 m above the lower ground at the north end, the round hall 19.5 m, the
deck 10 m. The hill climbs from the children's museum to the main building by about a storey and a half, so its deck is level with the
entrance; on level ground, as drawn, it stands too high. The outdoor stage is left out.
`along` runs 73.8 degrees, uphill from the front; `out` runs south.
"""


def draw(h):
    s = h.site(73.8, 37.8641, 127.7537)
    c = h.site(73.8, 37.86393, 127.75275)      # the children's museum
    deck = [(-42, 3.5), (-21, -26), (38, -26), (38, 3.5)]
    p = [
        # The main block: stone walls either side of a tall glass front set back between them.
        h.part(s.box(-5.8, 24, -40, 52), 0, 15.2),
        h.part(s.box(-7, -5.8, -40, -12), 0, 15.5),
        h.part(s.box(-7, -5.8, 22, 52), 0, 15.5),
        h.part(s.box(-7, -5.8, -12, 22), 13.6, 15.5),
        h.part(s.box(-7, -5.8, -12, 22), 0, 3.5),
        h.part(s.box(-5.5, 24.6, 52, 73), 0, 13),              # the lower south end
        h.part(s.circle(22.4, 1, 13.3), 0, 18.4),              # the round hall and its rim
        h.part(s.arc(22.4, 1, 12.2, 13.3, 0, 180), 18.4, 19.5),
        h.part(s.arc(22.4, 1, 12.2, 13.3, 180, 360), 18.4, 19.5),
        # The children's museum: a glazed floor under the deck, and the storey on it.
        h.part(c.box(-18, 38, -20, 3.5), 0, 8.4),
        h.part(c.ring(deck), 8.4, 10.2),
        h.part(c.box(-25.5, 2.5, -18, 2), 10.2, 14),
        h.part(c.box(-24.5, 1.5, -17, -5), 14, 16.5),
    ]
    p += [h.part(c.circle(a, o, .6, 12), 0, 8.4) for a, o in ((-20.5, -23.5), (-19, -8), (-28, 1.5), (-37, 1.5))]
    drum = [(24, -12.2), (29.1, -10.5), (33, -7), (35.2, -2.6), (35.7, 1), (35.2, 4.6), (33, 9), (29.1, 12.5), (24, 14.2)]
    o = [(-7, -40), (24, -40)] + drum + [(24, 52), (24.6, 52), (24.6, 73), (-5.5, 73), (-5.5, 52), (-7, 52)]
    mark = ['..####.....',
            '..####.....',
            '###########',
            '###########',
            '###...#####',
            '###...#####',
            '###...#####',
            '###########']
    return {'o': [s.ring(o), c.ring(deck)], 'p': p, 'v': 60, 'g': mark}
