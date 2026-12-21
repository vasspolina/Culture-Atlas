"""Mystetskyi Arsenal, Kyiv: the Old Arsenal of the Kyiv-Pechersk fortress, Lavrska Street 10-12 (street now named
vulytsia Ivana Mazepy on the east side), laid in 1784 and handed over on 25 May 1803; a weapons works through the
19th and 20th centuries, a national art and museum complex since 2005.

A closed rectangle with rounded outer corners round one large courtyard: two storeys of light-yellow Kyiv brick
with walls about 2 m thick, the ground floor under barrel vaults of 8.75 m span on two rows of columns, the upper
floor under timber trusses, and a low double-pitched roof running all round the ring, hipped at the four corners.
Four gates on the axes of the facades open into the courtyard; nothing stands in the courtyard now.

Sources: Ukrainian Wikipedia ("Мистецький арсенал": plan 168 by 135 m, rounded corners, two storeys, 2 m walls,
four gates); the Kleihues + Kleihues competition page (2008), which gives the existing eaves height as about 18 m
and shows the building in a massing model as a ring under a pitched roof; a 2008 street photograph on Wikimedia
Commons ("Lavra Wall, Arts Arsenal in Kiev.JPG") of the brick east front on the street, two tall storeys under a
low roof. The plan is OpenStreetMap's outline of the complex (relation 8818397: outer ring about 156 by 121 m on the
ground with its rounded corners, courtyard about 111 by 76 m), which matches the published plan within the wall
and cornice projection. Estimated: eaves at 17 m (the 18 m published is taken from the low side of the sloping
site) and a roof 5 m high over wings about 22 m deep. The four wings are drawn as one hipped part each, mitred at
the corners, so the roof turns the corner as one ring. Kleihues' dome for a concert hall was never built and is not
drawn; the 2026 drone damage to the roof of one wing is not drawn either.

No local frame is needed: the corners are OpenStreetMap's, as [lon, lat]. The long fronts run north-north-west
(bearing about 345); the street front faces east-north-east, so the camera looks west-south-west (v = 255). The
pin stands on the west wing.
"""

OUTER = [  # OpenStreetMap way 42975548, counter-clockwise from the south-west corner
    [30.5528592, 50.4333553], [30.5528799, 50.4333298], [30.5529061, 50.4333093], [30.5529544, 50.4332930],
    [30.5545973, 50.4335622], [30.5546382, 50.4335801], [30.5546663, 50.4336096], [30.5546718, 50.4336421],
    [30.5541146, 50.4349986], [30.5540783, 50.4350152], [30.5540360, 50.4350229], [30.5539897, 50.4350161],
    [30.5536842, 50.4349676], [30.5524179, 50.4347666], [30.5523562, 50.4347534], [30.5523281, 50.4347354],
    [30.5523086, 50.4347092]]
INNER = {  # way 50805898, the courtyard's corners
    'nw': [30.5527953, 50.4345578], 'sw': [30.5531925, 50.4335938],
    'se': [30.5542246, 50.4337664], 'ne': [30.5538274, 50.4347303]}

EAVES = 17.0
ROOF = 5.0


def draw(h):
    part = h.part
    o = OUTER

    def ring(pts):
        return [list(p) for p in pts] + [list(pts[0])]

    # Each wing from the middle of one rounded corner to the middle of the next, closed on the courtyard corners.
    wings = [
        o[1:7] + [INNER['se'], INNER['sw']],                  # south
        o[6:10] + [INNER['ne'], INNER['se']],                 # east, on the street
        o[9:15] + [INNER['nw'], INNER['ne']],                 # north
        o[14:17] + o[0:2] + [INNER['sw'], INNER['nw']],       # west
    ]
    p = [part(ring(w), 0, EAVES + ROOF, ROOF, 'hipped') for w in wings]
    outline = [ring(o), ring([INNER['nw'], INNER['ne'], INNER['se'], INNER['sw']])]
    return {
        'o': outline,
        'p': p,
        'v': 255,
        'g': [
            '...........',
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '####...####',
        ],
    }
