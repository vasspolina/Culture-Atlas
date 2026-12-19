"""Carnegie Hall, 881 Seventh Avenue at West 57th Street (William B. Tuthill with Adler & Sullivan, 1889 to 1891;
studio wings 1894 to 1897).

OpenStreetMap maps the hall (way 265148502, Wikidata Q200959) as one block of 55.2 m over the whole lot, which is
right in outline: 45.9 m along 57th Street by 61.6 m along Seventh Avenue, the published lot of 150 by 200 feet, with
the 1991 Carnegie Hall Tower notched into its east side. That outline is kept. The massing is from photographs on
Wikimedia Commons (from the corner of 57th Street and Seventh Avenue: "Carnegie Hall - Full (48155558466).jpg",
"Carnegie Hall, NYC.jpg", "57th St 7th Av td (2018-08-16) 03"; the 1899 view "showing added studio towers") and an
aerial image (Esri World Imagery), and the Wikipedia article: three parts in an L, the eight-storey original hall on
the corner, the sixteen-storey east studio tower on 57th Street and the thirteen-storey south wing on the corner of
56th Street, whose top carries a dome. Published: the lot, the storey counts. Estimated from the photographs (people
and the ground storey, 9.4 m, as the scale): the hall's main cornice 36 m and its arcaded eighth storey 46 m; the east
tower 62 m, set back about 4 m behind the hall's front with a roof garden before it (a tree stands there); the south
wing 52 m and its dome; the back wing on 56th Street 30 m. The tower's and the south wing's plans are read from the
aerial image, allowing for the lean of the picture.
`along` runs east along 57th Street from the Seventh Avenue corner; `out` runs south down the avenue to 56th Street.
"""


def draw(h):
    s = h.site(119.1, 40.7653376, -73.9799725)   # the corner of 57th Street and Seventh Avenue
    part = h.part
    W, D = 45.9, 61.6
    p = []
    # The original hall: the brick block to the main cornice, over the north three quarters of the lot.
    p.append(part(s.box(0, W, 0, 45.0), 0, 36.0))
    # Its eighth storey (the 1890s arcade that replaced the mansard), set back a little behind the cornice.
    p.append(part(s.box(1.2, 30.0, 1.2, 44.0), 36.0, 44.8))
    p.append(part(s.box(0.6, 30.6, 0.6, 44.6), 44.8, 46.0))
    # The skylit roof over the auditorium.
    p.append(part(s.box(9.0, 24.0, 8.0, 34.0), 46.0, 48.0, 2.0, 'gabled'))
    # East of the hall, behind the tower: the Resnick wing on the hall's roof (the tower's notch is left out).
    p.append(part(s.box(30.6, 40.3, 26.0, 45.0), 36.0, 40.0))
    # The east studio tower on 57th Street: sixteen storeys, a projecting top cornice and an attic.
    p.append(part(s.box(30.6, W, 4.0, 26.0), 0, 58.5))
    p.append(part(s.box(30.0, W + 0.3, 3.4, 26.6), 58.5, 60.0))
    p.append(part(s.box(31.4, W - 0.6, 4.8, 25.2), 60.0, 62.0))
    # The back wing on 56th Street, between the south wing and the Carnegie Hall Tower.
    p.append(part(s.box(18.0, W, 45.0, D), 0, 30.0))
    p.append(part(s.box(18.0, 39.6, 45.0, D), 30.0, 33.0))
    # The south wing at Seventh Avenue and 56th Street: thirteen storeys, a cornice, corner piers and a dome.
    p.append(part(s.box(0, 18.0, 45.0, D), 0, 50.5))
    p.append(part(s.box(-0.3, 18.3, 44.7, D + 0.3), 50.5, 52.0))
    for a, o in ((1.5, 46.5), (16.5, 46.5), (1.5, D - 1.5), (16.5, D - 1.5)):
        p.append(part(s.box(a - 1.3, a + 1.3, o - 1.3, o + 1.3), 52.0, 55.5, 1.8, 'dome'))
    p.append(part(s.circle(9.0, 53.3, 4.0, 24), 52.0, 57.5, 3.5, 'dome'))
    # The ground the hall covers, as OpenStreetMap outlines it (the notch is the Carnegie Hall Tower).
    o = s.ring([(W, 0.1), (W, 29.6), (40.3, 29.7), (40.3, 52.5), (W, 52.5), (W, 61.0), (39.6, 61.1), (39.6, 61.7),
                (0, 61.6), (0, 0)])
    # Its mark: the 57th Street front, the arcaded top storey and the entrance arches, the east tower above at left.
    mark = ['##.........',
            '##.........',
            '##.........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the corner of 57th Street and Seventh Avenue, looking south-south-east at the entrance front.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
