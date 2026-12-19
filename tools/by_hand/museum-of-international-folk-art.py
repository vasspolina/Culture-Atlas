"""Museum of International Folk Art, 706 Camino Lejo, Museum Hill, Santa Fe (John Gaw Meem, 1953; Girard Wing 1982,
Hispanic Heritage Wing 1988, a further wing of about 9,000 sq ft in 1998).

Pueblo Revival: flat-roofed stuccoed blocks with parapets, of one storey at two heights, round a central hall under a
hipped glass skylight. Sources: OpenStreetMap's footprint (way 370483915, named and addressed; it matches the aerial
to about a metre), Esri World Imagery at zoom 19 resampled into this frame, which gives every block's plan and the
skylight, and the photograph of the entrance on Wikimedia Commons ("Museum of International Folk Art, Santa Fe NM.jpg"),
which gives the heights against its 2.4 m doors: the entrance block about 7.3 m, the wing beside it about 4.8 m.
Published: the architect, the dates and the footprint. Estimated: every other height, from that photograph and from the
shadows in the aerial (the large galleries to the north and south east cast the longest, about 8 m; the courtyard
blocks and annexes to the west are lower); which wing is which date is not established and is not drawn as such.
`along` runs north-north-east up the east front to the north west face (bearing 60, the building's grid); `out` runs
square to it, toward the south east. The north west face is at out = -36.4, the east (entrance) front at along = 33.5,
facing Milner Plaza.
"""


def draw(h):
    s = h.site(60, 35.66404, -105.92655)
    part = h.part
    p = []
    # The north gallery block, the largest roof, with the low strip on its north west face.
    p.append(part(s.box(-25.6, 16.9, -36.4, -13.0), 0, 8.0))
    p.append(part(s.box(-14.7, -2.7, -39.7, -36.4), 0, 4.5))
    # Low annexes stepping out on the west.
    p.append(part(s.box(-36.2, -25.6, -15.9, -6.9), 0, 4.0))
    p.append(part(s.box(-29.8, -25.6, -21.7, -15.9), 0, 4.0))
    p.append(part(s.box(-32.0, -27.6, -6.9, 0.1), 0, 4.0))
    p.append(part(s.ring([(-25.5, 5.7), (-31.2, 12.0), (-25.5, 17.3)]), 0, 3.5))
    # The west range between the galleries, its roof full of plant.
    p.append(part(s.box(-27.6, -5.6, -13.0, 6.4), 0, 5.5))
    # The south west block, with a dark gabled skylight on its roof.
    p.append(part(s.ring([(-25.5, 6.4), (-9.6, 6.4), (-9.6, 29.6), (-16.7, 29.6), (-16.7, 32.6), (-25.5, 32.6)]), 0, 6.5))
    p.append(part(s.box(-15.4, -10.4, 6.6, 16.0), 6.5, 8.0, 1.5, 'gabled'))
    # The central hall and its hipped glass skylight.
    p.append(part(s.box(-5.6, 13.75, -13.0, 6.4), 0, 8.0))
    p.append(part(s.box(-5.0, 13.2, -12.4, 5.8), 8.0, 10.5, 2.5, 'hipped'))
    # The lower link south of the hall, and the large south east gallery.
    p.append(part(s.box(-9.6, 17.5, 6.4, 12.0), 0, 6.0))
    p.append(part(s.box(-10.7, 17.5, 12.0, 33.2), 0, 8.0))
    # The entrance block on Milner Plaza, its recessed portal at the middle of the front.
    p.append(part(s.box(13.75, 33.5, -13.0, 15.6), 0, 7.3))
    p.append(part(s.box(31.5, 33.5, 0.0, 10.0), 0, 7.6))
    # Plant yards and service rooms at the north east corner.
    p.append(part(s.box(16.9, 29.7, -28.9, -13.0), 0, 4.5))
    p.append(part(s.box(29.7, 38.4, -24.9, -14.9), 0, 4.5))
    # The low windowed wing south of the entrance, and the strip that closes the south east corner.
    p.append(part(s.box(17.5, 31.0, 15.6, 35.0), 0, 4.8))
    p.append(part(s.box(11.3, 28.6, 33.2, 39.9), 0, 4.8))
    # The ground it covers: OpenStreetMap's outline, as along/out in this frame.
    outline = [(-16.7, 32.6), (-25.5, 32.7), (-25.6, 17.3), (-31.2, 12.0), (-25.3, 5.7), (-27.6, 5.8), (-27.6, 0.1),
               (-32.0, 0.1), (-32.0, -6.9), (-36.2, -6.9), (-36.2, -15.9), (-29.7, -15.9), (-29.8, -21.7), (-25.7, -21.7),
               (-25.8, -36.4), (-14.7, -36.4), (-14.7, -39.7), (-2.7, -39.7), (-2.7, -36.6), (16.9, -36.7), (16.9, -28.9),
               (29.7, -29.0), (29.7, -24.9), (38.4, -24.9), (38.5, -14.9), (33.4, -14.8), (33.5, 15.6), (31.0, 15.6),
               (31.1, 35.0), (28.6, 35.0), (28.6, 39.7), (11.3, 39.9), (11.3, 33.2), (-10.7, 33.3), (-10.7, 29.6),
               (-16.7, 29.6)]
    # Its mark: the entrance as in the photograph, the tall block with its deep portal and the low wing beside it.
    mark = ['..#########',
            '..#########',
            '..##.....##',
            '####.....##',
            '####.....##',
            '#.##.....##',
            '####.....##',
            '###########']
    # The camera looks west-south-west across Milner Plaza at the entrance front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 240, 'g': mark}
