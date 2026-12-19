"""Civic Opera Building, 20 North Wacker Drive, Chicago, home of the Lyric Opera of Chicago (Graham, Anderson, Probst &
White, 1927-1929).

The building is Samuel Insull's "chair": a 45-storey office tower (the back) on the Wacker Drive side, two 22-storey
office wings (the arms) at the Washington Street and Madison Street ends, and the lower opera house block (the seat)
between them on the river side, the chair turned to face west across the Chicago River. Sources: the Wikipedia
articles on the Civic Opera Building and the Civic Opera House (45 and 22 storeys, 555 ft = 169.2 m), the City of
Chicago landmark listing (12-storey seat, 22-storey arms, 45-storey back), and photographs on Wikimedia Commons:
"Opera Building Like a Chair (16913104492).jpg" and "Chicago - Chicago River - Civic Opera Building.jpg" (from the
river), "Civic Opera Building Chicago.jpg" (the seat's river wall with the tower behind), the postcards "New Civic
Opera Building, Chicago, Illinois (NBY 414970).jpg" and "Chicago Civic Opera, Chicago - Postcard.png" (from across the
river to the southwest, showing the tower's stepped crown and its low hipped cap), "Civic Opera House.jpg" (the Wacker
Drive portal) and "Chicago Civic Opera Building (49289031467).jpg" (the two-storey arcade along Wacker Drive).

The plan is OpenStreetMap's: the outline (way 124865443, named Civic Opera House) and its building parts, an L-shaped
wing at each end, the seat between them on the river side, the tower slab against Wacker Drive and the arcade roof in
front of it; they agree with the photographs and are kept as they are, in metres east and north of the pin. Published:
the 169.2 m top and the storey counts. Estimated from the storey counts and the photographs: the tower shaft to 150 m,
its crown in two steps to 164 m and the hipped cap to 169.2 m; the wings to 78 m with a sloping metal top to 84 m; the
seat to 50 m with the metal-clad block over the stage to 57 m; the arcade roof at 9 to 12 m. `along` runs north (the
frame is turned 1.2 degrees to follow the tower's Wacker Drive face), `out` runs east toward Wacker Drive.
"""


def draw(h):
    s = h.site(358.8)
    part = h.part

    def ring(pts):
        """A ring from metres east and north of the pin."""
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The arms: an L-shaped 22-storey wing at each end, the long leg against Wacker Drive, with a sloping metal top.
    north = ring([(22.8, 12.4), (22.5, 43.5), (-5.1, 43.4), (-23.5, 42.7), (-26.4, 22.7), (3.1, 23.4), (3.5, 11.9)])
    south = ring([(24.0, -44.4), (4.0, -44.8), (4.2, -56.4), (-33.0, -57.0), (-33.6, -76.9), (24.6, -75.9)])
    for wing in (north, south):
        p.append(part(wing, 0, 78.0))
    # The sloping tops, drawn over each wing's two legs.
    p.append(part(s.box(13.0, 42.0, 4.5, 21.5), 78.0, 84.0, 5.0, 'mansard'))
    p.append(part(s.box(24.0, 42.0, -24.5, 4.5), 78.0, 84.0, 5.0, 'mansard'))
    p.append(part(s.box(-74.5, -45.5, 5.0, 23.0), 78.0, 84.0, 5.0, 'mansard'))
    p.append(part(s.box(-75.5, -58.0, -32.0, 5.0), 78.0, 84.0, 5.0, 'mansard'))
    # The seat: the opera house's river block between the wings, and the metal-clad block over the stage behind its middle.
    seat = ring([(4.2, -56.4), (-33.0, -57.0), (-31.9, -22.5), (-26.4, 22.7), (3.1, 23.4), (3.8, -7.5), (1.2, -7.5),
                 (1.5, -26.9), (3.6, -26.9)])
    p.append(part(seat, 0, 50.0))
    p.append(part(s.box(-28.0, -6.0, -26.0, -8.0), 50.0, 57.0))
    # The back: the 45-storey slab against Wacker Drive, its crown stepping in twice to a low hipped cap.
    tower = ring([(3.5, 11.9), (3.8, -7.5), (1.2, -7.5), (1.5, -26.9), (3.6, -26.9), (4.0, -44.8), (24.0, -44.4),
                  (22.8, 12.4)])
    p.append(part(tower, 0, 150.0))
    p.append(part(s.box(-41.5, 9.0, 4.5, 20.5), 150.0, 158.0))
    p.append(part(s.box(-36.0, 3.5, 6.5, 18.5), 158.0, 164.0))
    p.append(part(s.box(-30.0, -2.5, 8.0, 17.0), 164.0, 169.2, 5.2, 'hipped'))
    # The arcade along Wacker Drive: its roof on two-storey columns (the columns are left out).
    arcade = ring([(24.4, -72.6), (30.3, -72.5), (27.8, 41.1), (22.7, 41.1), (22.8, 12.4)])
    p.append(part(arcade, 9.0, 12.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = ring([(-5.1, 43.4), (22.5, 43.5), (22.7, 41.1), (27.8, 41.1), (30.3, -72.5), (24.4, -72.6), (24.6, -75.9),
              (-33.6, -76.9), (-31.9, -22.5), (-23.5, 42.7)])
    # Its mark: the chair seen from the river, the tower's back between the two arms, the seat in front.
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '...#####...',
            '##.#####.##',
            '##.#####.##',
            '##.......##',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '###########']
    # Seen from across the river, as in the photographs and postcards: the camera looks east at the chair.
    return {'o': [o], 'p': p, 'v': 80, 'g': mark}
