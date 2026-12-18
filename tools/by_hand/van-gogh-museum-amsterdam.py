"""Van Gogh Museum, Museumplein, Amsterdam (Gerrit Rietveld, finished by Van Dillen and Van Tricht, 1973; exhibition
wing Kisho Kurokawa, 1999; entrance hall Kisho Kurokawa Architect & Associates with Hans van Heeswijk, 2015).

OpenStreetMap's mapped file holds only Rietveld's building on the Paulus Potterstraat, and holds it well: seven parts,
the low wings at 5 and 6 m, the body at 12 and 18 m, the glazed stair at 16 m and the core at 20 m, which agree with
the photographs (Wikimedia Commons, "Exterior of the Van Gogh Museum 20180702.jpg", "Van Gogh Museum
(41843540794).jpg", "Van Gogh Museum in Amsterdam.jpg"). Those parts are kept. The oval to the south of it was missing
and is added from OpenStreetMap's own outline of it (way 441830027, read on 17 Dec 2026), which a chord divides in
two: the half toward the Museumplein lawn is Kurokawa's wing, the half toward Rietveld's building the glass hall that
stands where the wing's pond was. No heights of either are published: OpenStreetMap gives 10 m for the wing and 8 m
for the hall; in the photographs the hall's glass wall stands well above Rietveld's 6 m wing beside it, so it is
drawn at 10 m with its roof to 11 m (an estimate), and the wing's metal roof as steps from 7 to 10 m. The print room's cube on the lawn side is
placed by eye. Everything is in metres east and north of the pin, which sits in Rietveld's core.
"""

# The oval, clockwise from its west end: first the hall's curve, round the north, to the east end.
HALL = [(-7.9, -52.8), (-7.8, -50.4), (-7.4, -48.0), (-6.8, -45.7), (-6.1, -43.5), (-5.0, -41.3), (-3.8, -39.2),
        (-2.4, -37.2), (-0.9, -35.2), (0.7, -33.4), (2.7, -31.6), (4.8, -29.7), (7.1, -28.0), (9.4, -26.5),
        (11.8, -25.2), (13.9, -24.1), (16.2, -23.1), (18.5, -22.3), (20.9, -21.7), (23.1, -21.3), (25.0, -21.0),
        (26.8, -21.0), (28.7, -21.0), (30.5, -21.3), (32.3, -21.7), (34.1, -22.4), (35.7, -23.2), (37.0, -24.2),
        (38.2, -25.3), (39.3, -26.6), (40.3, -28.0), (41.1, -29.5)]
# Then the wing's curve, round the south, back to the west end.
WING = [(41.1, -29.5), (41.6, -31.6), (41.8, -33.6), (41.7, -35.6), (41.5, -37.6), (41.1, -39.6), (40.4, -41.8),
        (39.5, -44.0), (38.4, -46.0), (37.1, -47.9), (35.7, -49.9), (33.9, -52.0), (32.0, -53.9), (30.0, -55.7),
        (27.9, -57.4), (25.7, -58.9), (23.4, -60.3), (21.0, -61.6), (18.6, -62.7), (16.3, -63.5), (13.9, -64.2),
        (11.4, -64.7), (9.0, -65.0), (6.7, -65.0), (4.5, -64.8), (2.3, -64.4), (0.1, -63.9), (-1.3, -63.3),
        (-2.6, -62.5), (-3.8, -61.6), (-4.8, -60.5), (-5.8, -59.3), (-6.5, -58.1), (-7.1, -56.7), (-7.6, -55.2),
        (-7.9, -52.8)]
MID = (16.6, -41.2)     # the middle of the chord between them


def draw(h):
    s = h.site(0)       # along = north, out = east
    part = h.part

    def ring(pts, f=1.0):
        """The points, drawn in toward the middle of the chord by the factor f."""
        return s.ring([(MID[1] + (n - MID[1]) * f, MID[0] + (e - MID[0]) * f) for e, n in pts])

    # Rietveld's building, as mapped.
    p = [list(q) for q in h.mapped['p']]
    # The entrance hall: a curved glass wall, and the swell of its glass roof.
    p.append(part(ring(HALL), 0, 10.0))
    p.append(part(ring(HALL, 0.80), 10.0, 11.0))
    # Kurokawa's wing: the stone wall round the lawn side, and the metal roof stepping up to the chord.
    p.append(part(ring(WING), 0, 7.0))
    p.append(part(ring(WING, 0.84), 7.0, 8.5))
    p.append(part(ring(WING, 0.62), 8.5, 10.0))
    # The print room: a cube that stands out of the wing's curve toward the lawn.
    f = h.site(158, *reversed(s.at(-62.5, 19.5)))
    p.append(part(f.box(-2, 7, -4.5, 4.5), 0, 9.0))
    o = list(h.mapped['o']) + [ring(HALL + WING[1:-1])]
    # Its mark: Rietveld's stepped cubes with the core on top, and the oval's low curve in front.
    mark = ['....###....',
            '....###....',
            '.#########.',
            '.#########.',
            '.#########.',
            '###########',
            '###########',
            '...........',
            '..#######..',
            '.#########.',
            '###########']
    # Seen from the Museumplein lawn, looking north-west: the oval in front, Rietveld's cubes behind it.
    return {'o': o, 'p': p, 'v': 320, 'g': mark}
