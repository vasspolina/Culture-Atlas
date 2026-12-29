"""Vanhaerents Art Collection, rue Anneessens / Anneessensstraat 29, Brussels: a former warehouse of 1926 (La Libre gives
3500 m2 on three floors), turned into the family's collection house in 2007.

Two joined buildings in the middle of a town block: a white three-storey front building on rue Anneessens with four broad
skylights across its roof, and behind it a long top-lit hall under one low-pitched gable, reached through a lower link.

Sources: OpenStreetMap ways 255566836 (number 29) and 255567165 (the rear hall, no address), outlines used as they are;
the open 1 m surface and terrain models of DHMV II (flown 2013-2015), which cover Brussels; the newest Flemish aerial;
photographs of the front and its west side wall, and of the inside (La Libre, visit.brussels, ilfac.be, the lender's page
at auboutdemesreves-lille3000.com).
Measured: front building walls about 10.5 m, roof 13 m, skylights 13.6 m; link 9.5 m and 11.4 m; rear hall eaves 13 m,
ridge 16.4 m. Concluded, not published: that the rear hall is part of the collection. The inside photographs show a long
three-level hall with a pitched roof, steel trusses and skylights in both slopes along its length, which only this roof
has, and the two footprints on three floors come near the 3500 m2 given.

Frame: origin at 50.84792, 4.3411; `along` runs east, `out` south, towards the street.
"""


def draw(h):
    s = h.site(90, 50.84792, 4.3411)
    P, R = h.part, s.ring
    front = [(-7.9, -21.2), (-4.9, -30.5), (9.9, -25.8), (9.4, -23.7), (8.5, -20.5), (9.1, -20.5), (6.1, 8.4), (-7.0, 7.0),
             (-6.3, 0.7), (-4.9, -12.6), (-4.0, -21.1)]
    rear = [(-4.9, -30.5), (6.8, -65.7), (21.4, -60.8), (9.9, -25.8)]
    f = h.site(95.5, 50.84792, 4.3411)      # the front building's own direction
    parts = [
        # the front building and the parapet on the street
        P(R([(6.1, 8.4), (-7.0, 7.0), (-4.65, -15.0), (8.5, -14.6)]), 0, 13.0, 2.6, 'gabled'),
        P(R([(6.1, 8.4), (-7.0, 7.0), (-6.95, 6.5), (6.15, 7.9)]), 0, 11.6),
        # the link behind it
        P(R([(-4.65, -15.0), (-4.0, -21.1), (9.1, -20.5), (8.5, -14.6)]), 0, 9.5),
        P(R([(-7.9, -21.2), (-4.9, -30.5), (9.9, -25.8), (8.5, -20.5), (-4.0, -21.1)]), 0, 11.4),
        # the rear hall (its strips of skylight lie flush in the slopes)
        P(R(rear), 0, 16.4, 3.4, 'gabled'),
    ]
    # the four skylights across the front roof
    for o0 in (-14.6, -9.1, -3.6, 1.9):
        parts.append(P(f.box(-4.8, 4.9, o0, o0 + 3), 10.8, 13.7, 1.9, 'gabled'))
    g = ['....##.....',
         '..######...',
         '.########..',
         '###########',
         '#.##.##.###',
         '###########',
         '#.##.##.###',
         '###########',
         '#.##.##.###',
         '#.##.##.###',
         '###########']
    return {'o': [R(front), R(rear)], 'p': parts, 'v': 30, 'g': g}
