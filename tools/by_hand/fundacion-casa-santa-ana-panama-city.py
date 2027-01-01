"""Fundacion Casa Santa Ana, El Terraplen, Avenida Pablo Arosemena at Calle 14 Este, Santa Ana, Panama City.
A two-storey corner house of the old quarter, fitted out as an art space that opened in 2021.

From the foundation's own picture of the corner with its address, the view on the Casco Viejo listing, the square-on
view of the short front during the Zanele Muholi show (Pinta's page), and Esri's imagery. A long two-storey bar
under a low tiled roof with deep eaves, its short end on the avenue and its long side on the lane; a balcony runs
round both street sides at the upper floor (left out here, as a rail on brackets). The plan is OpenStreetMap's
outline (way 697003212, which carries the name). Heights are read from the doors in the photographs: the ground
floor is about a door and three quarters, the upper floor a door and a half, which puts the eaves near 7.8 m; the
roof's rise is an estimate.
`along` runs east, `out` runs south, from the pin.
"""


def draw(h):
    s = h.site(90)
    ring = [(-12.0, 11.8), (-17.3, -2.1), (12.9, -7.8), (17.5, 2.1), (6.1, 5.8), (5.6, 4.2), (-3.2, 5.6), (-2.3, 8.6)]
    p = [h.part(s.ring(ring), 0, 7.8)]
    # The roof over the long bar, with the eaves standing out over the two street sides.
    p.append(h.part(s.ring([(-17.9, -2.6), (13.3, -8.5), (18.3, 2.3), (-14.6, 8.5)]), 7.8, 9.5, 1.7, 'hipped'))
    mark = ['.#########.',
            '###########',
            '#.........#',
            '###########',
            '#.##.##.#.#',
            '#.##.##.#.#']
    # From the corner of the avenue and the lane, looking south-west, as in the foundation's picture.
    return {'o': [s.ring(ring)], 'p': p, 'v': 235, 'g': mark}
