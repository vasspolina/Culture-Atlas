"""National Museum of Cambodia, Phnom Penh (George Groslier, 1917 to 1920; the end wings of the east front added 1924).

Red one-storey galleries in a Khmer style taken from temple prototypes, set round a square courtyard garden with four
ponds and a small pavilion in the middle; the long east front faces Veal Preah Man square and the Royal Palace grounds.
OpenStreetMap maps it as two flat blocks with no heights (relation 1400433, the courtyard square, and way 446075047,
named for the museum, the east range; fetched from the OpenStreetMap API on 19 Dec 2026). Their outline agrees with the
Esri satellite view and is redrawn here in metres, refined from that view: the north, west and south ranges round the
court, a pavilion at each west corner and at the middle of each side, the east range from end pavilion to end pavilion
with the entrance pavilion in its middle and a cross-gabled pavilion where the north and south ranges meet it.
Photographs seen (Wikimedia Commons): the east front from the square ("Far shot of the National Museum"), the entrance
portico up close, the courtyard and its pavilion from the entrance, and a drone view over the square. Published: the
dates, the architect, the 1924 end wings (Wikipedia). No height or plan dimension is published that I could find:
the plan sizes are measured from the mapped outline and the satellite view; every height is an estimate from the
photographs (plinth 1.5 m, gallery eaves about 6.5 m, ridges 13 m, pavilion ridges 14.5 m, the entrance gable 17 m,
the spire over the entrance 28 m and the two at the side pavilions 23 m). The roofs are tiered in two: a low skirt
over the verandas, then the steep main roof, as the photographs show.
`along` runs north-north-west with the east front (bearing 337); `out` runs east-north-east, out of the front to the
square. The courtyard lies between along = -9 and 19 and between out = -49 and -12; the entrance steps reach out = 18.
"""

COURT = [(-9, -49), (19, -49), (19, -12), (13.5, -12), (13.5, -16), (-4.5, -16), (-4.5, -12), (-9, -12)]
OUTER = [(-47, -10), (-47, 13), (-32, 13), (-32, 12), (0, 12), (0, 15.5), (1, 15.5), (1, 18), (8, 18), (8, 15.5),
         (9, 15.5), (9, 12), (41, 12), (41, 13), (56, 13), (56, -10), (41, -10), (41, -12), (35, -12), (35, -25),
         (41, -25), (41, -35), (35, -35), (35, -49), (37, -49), (37, -69), (20, -69), (20, -67), (11, -67), (11, -70),
         (-1, -70), (-1, -67), (-10, -67), (-10, -69), (-27, -69), (-27, -49), (-25, -49), (-25, -36), (-31, -36),
         (-31, -26), (-25, -26), (-25, -12), (-32, -12), (-32, -10)]


def draw(h):
    s = h.site(337, 11.56546, 104.9293)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    def hall(a0, a1, o0, o1, ridge=13.0, eave=6.5, skirt=2.5):
        """A gallery: the veranda skirt over the whole width, and the steep main roof set in from the long sides."""
        box(a0, a1, o0, o1, 0, 5.0)
        if a1 - a0 > o1 - o0:
            box(a0, a1, o0 + skirt, o1 - skirt, 0, ridge, ridge - eave, 'gabled')
        else:
            box(a0 + skirt, a1 - skirt, o0, o1, 0, ridge, ridge - eave, 'gabled')

    # The east range, between its end pavilions; then the north and south ranges, whose ridges run on across it to
    # the gables on the front, and the west range at the back of the court.
    hall(-33, 42, -12, 11)
    hall(19, 35, -49, 11, 13.5)
    hall(-25, -9, -49, 11, 13.5)
    hall(-26, 36, -67, -49)

    # The two west corner pavilions, under hipped roofs a little higher than the ranges.
    for a0, a1 in ((20, 37), (-27, -10)):
        box(a0, a1, -69, -49, 0, 5.0)
        box(a0 + 2, a1 - 2, -67, -51, 0, 15.0, 8.5, 'hipped')

    # The pavilions at the middle of the north, south and west sides: cross gables over the ranges, ends outwards.
    box(19, 41, -35, -25, 0, 14.5, 7.5, 'gabled')
    box(-31, -9, -36, -26, 0, 14.5, 7.5, 'gabled')
    box(-1, 11, -70, -47, 0, 14.5, 7.5, 'gabled')

    # The cross-gabled pavilions on the front where the north and south ranges meet the east range, each with a
    # spire over the crossing.
    for a in (27, -17):
        box(a - 6, a + 6, -12, 13, 0, 14.5, 7.5, 'gabled')
        box(a - 1.5, a + 1.5, -3.5, -0.5, 12.0, 17.0)
        box(a - 1.1, a + 1.1, -3.1, -0.9, 17.0, 19.0)
        p.append(part(s.circle(a, -2, 1.0, 12), 19.0, 23.0, 4.0, 'cone'))

    # The end pavilions of 1924, gables to the front.
    for a0, a1 in ((41, 56), (-47, -32)):
        box(a0, a1, -10, 12, 0, 5.5)
        box(a0 + 1.5, a1 - 1.5, -10, 13, 0, 14.5, 7.5, 'gabled')

    # The entrance pavilion in the middle of the front, in two tiers: the lower roof across the whole pavilion, the
    # tall gable over the portico, the steps, and the tall spire over the crossing behind the gable.
    box(-4.5, 13.5, -16, 12, 0, 11.0, 4.5, 'gabled')
    box(-1, 10, -16, 15.5, 0, 17.0, 8.5, 'gabled')
    box(1, 8, 15.5, 18, 0, 1.5)
    box(2.5, 6.5, -3, 1, 14.0, 19.5)
    box(3.0, 6.0, -2.5, 0.5, 19.5, 22.0)
    p.append(part(s.circle(4.5, -1, 1.3, 12), 22.0, 28.0, 6.0, 'cone'))

    # The small pavilion in the middle of the courtyard, gable to the entrance, with its own spire.
    box(3, 7, -31.5, -25.5, 0, 6.5, 2.5, 'gabled')
    p.append(part(s.circle(5, -28.5, 0.7, 10), 6.5, 10.5, 4.0, 'cone'))

    # Its mark: the east front, the tall entrance gable with its spire between the two side gables with theirs.
    mark = ['.....#.....',
            '.#...#...#.',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    outline = [s.ring(OUTER), s.ring(COURT), s.box(3, 7, -31.5, -25.5)]
    # Seen from the square, looking west-south-west at the east front and the entrance.
    return {'o': outline, 'p': p, 'v': 247, 'g': mark}
