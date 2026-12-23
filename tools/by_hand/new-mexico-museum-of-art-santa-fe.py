"""New Mexico Museum of Art, 107 West Palace Avenue, Santa Fe (Rapp & Rapp, Isaac Rapp, 1917), at the north west corner
of Palace and Lincoln Avenues, a block off the Plaza.

Pueblo Revival: flat-roofed stuccoed blocks of one and two storeys round an open courtyard. The St Francis Auditorium
fills the west wing, behind a mission-church front on Palace Avenue with two bell towers. A two-storey block with
loggias holds the corner of Palace and Lincoln, and one-storey ranges run along Palace Avenue and down Lincoln Avenue.
Sources: OpenStreetMap's relation 6819957 (named, with Wikidata), whose parts give the plan and the storeys (2 for the
U of the auditorium wing, the north range and the corner block, 1 for the ranges on the streets, 3 for the towers);
Esri World Imagery, which shows the same plan round the courtyard; and the photograph from the corner of Palace and
Lincoln on Wikimedia Commons ("Newmexico_museumofart.jpg"), which gives the heights against a man standing at the
Lincoln front. Published: the architect, the date, the storeys mapped. Estimated from that photograph: the two-storey
blocks about 8 m, the corner block 8.5 m, the one-storey ranges 4.5 to 5 m, the auditorium roof about 10.5 m, the
towers about 12.5 m with their rounded caps.
`along` runs east-south-east along the Palace Avenue front (bearing 108, the street grid); `out` runs square to it,
toward Palace Avenue (south-south-west). The origin is the pin, which stands on the two-storey east wing, north of the corner block.
The Palace front is at out = 25.1, the Lincoln front at along = 6 to 7, the north side at out = -10.7, the west end at
along = -41.5.
"""


def draw(h):
    s = h.site(108)
    part = h.part
    p = []
    # The two-storey U: the auditorium wing, the north range and the corner block (OpenStreetMap way 1516627261).
    two = [(-36.4, 25.1), (-36.4, 22.3), (-39.5, 22.3), (-39.4, 0.2), (-41.5, 0.2), (-41.5, -7.8), (-37.3, -7.8),
           (-37.2, -10.7), (-28.7, -10.7), (-28.7, -8.3), (-23.2, -8.2), (-23.2, -6.8), (7.2, -6.8), (7.1, -0.2),
           (1.8, -0.2), (1.8, 12.5), (2.9, 12.5), (2.9, 25.2), (-5.2, 25.1), (-5.1, 16.8), (-4.0, 16.8), (-3.9, 6.2),
           (-7.2, 6.2), (-7.2, 0.3), (-9.7, 0.3), (-9.7, -1.6), (-23.6, -1.7), (-23.6, -0.5), (-26.6, -0.5),
           (-26.6, 22.3), (-29.7, 22.3), (-29.7, 25.1)]
    p.append(part(s.ring(two), 0, 8.0))
    # The corner block on Palace and Lincoln, a little higher.
    p.append(part(s.box(-5.2, 2.9, 6.2, 25.15), 0, 8.5))
    # St Francis Auditorium, rising over the west wing, and the entrance front between the towers.
    p.append(part(s.box(-39.4, -26.6, 2.0, 22.3), 0, 10.5))
    p.append(part(s.box(-36.4, -29.7, 22.3, 25.1), 0, 9.0))
    # The two bell towers on Palace Avenue, three storeys with rounded caps.
    for a0 in (-39.5, -29.7):
        p.append(part(s.box(a0, a0 + 3.1, 22.3, 25.1), 0, 12.5, 1.0, 'round'))
    # One-storey ranges: along Palace Avenue, down Lincoln Avenue, on the north side and at the north west corner.
    p.append(part(s.ring([(-26.6, 25.1), (-5.2, 25.1), (-5.1, 16.8), (-4.0, 16.8), (-3.9, 6.2), (-7.2, 6.2),
                          (-7.2, 17.4), (-26.6, 17.4)]), 0, 5.0))
    p.append(part(s.ring([(2.9, 25.2), (6.0, 25.2), (6.0, 17.6), (4.8, 17.6), (4.9, 12.3), (5.6, 12.3), (5.6, 6.4),
                          (7.1, 6.5), (7.1, -0.2), (1.8, -0.2), (1.8, 12.5), (2.9, 12.5)]), 0, 4.5))
    p.append(part(s.ring([(-28.7, -9.8), (1.5, -9.7), (1.5, -6.8), (-23.2, -6.8), (-23.2, -8.2), (-28.7, -8.3)]), 0, 4.5))
    p.append(part(s.box(-41.5, -37.25, -10.7, -7.8), 0, 4.0))
    # The ground it covers: the outer edge of the mapped parts (the courtyard inside is open).
    outline = [(-41.5, -10.7), (-28.7, -10.7), (-28.7, -9.8), (1.5, -9.7), (1.5, -6.8), (7.2, -6.8), (7.1, 6.5),
               (5.6, 6.4), (5.6, 12.3), (4.9, 12.3), (4.8, 17.6), (6.0, 17.6), (6.0, 25.2), (-39.5, 25.1),
               (-39.5, 22.3), (-39.4, 0.2), (-41.5, 0.2)]
    # Its mark: the Palace Avenue front as seen from the corner, the two towers, the low range, the two-storey block.
    mark = ['.#.#.......',
            '.#.#.......',
            '####..#####',
            '####..#####',
            '##########.',
            '###########',
            '###########']
    # The camera looks north west from the corner of Palace and Lincoln, at both street fronts.
    return {'o': [s.ring(outline)], 'p': p, 'v': 320, 'g': mark}
