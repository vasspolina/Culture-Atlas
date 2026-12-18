"""Rwanda Art Museum, Kanombe, Kigali: the former presidential palace, a 1970s villa built for President Juvénal
Habyarimana (architect not published), opened as the Presidential Palace Museum in 2009 and renamed in 2018.

Sources: OpenStreetMap way 262676419 ("Rwanda Art Museum", old name Palais Présidentiel, wikidata Q16678464), a 31 by
39 m L-shaped outline round the pin; Esri World Imagery at zoom 19, which shows the roofs larger than that outline:
a dark tiled main roof about 24.5 by 17 m, a strip of lighter roof along its south side, lighter single-storey roofs
to the north and northeast and a dark one to the east, and a paved forecourt to the south, towards the gates in
the southwest. Photographs on Wikimedia Commons ("Outside Presidential Palace Museum Kigali Rwanda" 01, 03, 29, 31,
August 2024) show a two-storey white and brick house with a cantilevered first-floor balcony, a hipped tiled roof with
gabled dormers and a white gabled stack above the ridge, a single-storey porch with a hipped roof before the entrance
front, and a lower glazed wing with a hipped roof beside it. No dimensions are published: every plan figure is read
off the imagery and every height is estimated from the photographs by counting storeys (ground floor 3.6 m, eave
7.3 m, main ridge 11.6 m, stack 12.8 m, single-storey wings 3.4 to 5.4 m). The east wing is drawn two storeys high
because its roof matches the main roof in the imagery; no photograph shows it clearly.

`along` runs east along the south (entrance) front, 3.3 degrees south of east as the mapped outline lies; `out` runs
south. Both are metres from the pin, which stands on the building where the north wing meets the house.
"""


def draw(h):
    s = h.site(93.3)
    part = h.part
    p = []
    # The house: a full ground storey, the first floor set in behind its balcony, the hipped roof over both.
    p.append(part(s.box(-16.5, 8.0, 1.0, 18.0), 0, 3.6))
    p.append(part(s.box(-15.5, 7.0, 2.0, 17.0), 3.6, 7.3))
    p.append(part(s.box(-16.3, 7.8, 1.2, 17.8), 7.3, 11.6, 4.3, 'hipped'))
    # Its dormers: three on the south slope, two on the north, one on each end.
    for a in (-10.0, -3.5, 3.0):
        p.append(part(s.box(a - 1.0, a + 1.0, 13.6, 16.4), 8.0, 10.3, 1.0, 'gabled'))
    for a in (-8.0, 0.5):
        p.append(part(s.box(a - 1.0, a + 1.0, 2.6, 5.4), 8.0, 10.3, 1.0, 'gabled'))
    p.append(part(s.ring([(-15.6, 8.5), (-12.6, 8.5), (-12.6, 10.5), (-15.6, 10.5)]), 8.0, 10.3, 1.0, 'gabled'))
    p.append(part(s.ring([(4.4, 8.5), (7.4, 8.5), (7.4, 10.5), (4.4, 10.5)]), 8.0, 10.3, 1.0, 'gabled'))
    # The white gabled stack that stands above the ridge.
    p.append(part(s.box(-7.0, -5.8, 6.0, 12.6), 9.5, 12.8, 0.8, 'gabled'))
    # The entrance porch along the south front, one storey under a hipped roof.
    p.append(part(s.box(-16.5, 8.0, 18.0, 24.5), 0, 3.4))
    p.append(part(s.box(-16.7, 8.2, 18.0, 24.7), 3.4, 5.3, 1.9, 'hipped'))
    # A lower band along the west end, one storey with its own hipped roof.
    p.append(part(s.box(-21.5, -16.5, 3.0, 17.0), 0, 3.4))
    p.append(part(s.box(-21.7, -16.5, 2.8, 17.2), 3.4, 5.2, 1.8, 'hipped'))
    # North of the house: a flat-roofed strip and the single-storey north wing.
    p.append(part(s.box(-16.5, -3.5, -3.6, 1.0), 0, 3.4))
    p.append(part(s.box(-3.5, 5.7, -11.0, 1.0), 0, 3.4))
    p.append(part(s.box(-3.7, 5.9, -11.2, 1.0), 3.4, 4.8, 1.4, 'hipped'))
    # The northeast wing: one tall glazed storey under a hipped roof.
    p.append(part(s.box(5.7, 18.5, -21.0, -4.0), 0, 3.6))
    p.append(part(s.box(5.5, 18.7, -21.2, -3.8), 3.6, 5.4, 1.8, 'hipped'))
    # The east wing, two storeys under a low hipped roof, with a one-storey strip on its east side.
    p.append(part(s.box(6.5, 14.5, -4.0, 5.5), 0, 7.0))
    p.append(part(s.box(6.3, 14.7, -4.2, 5.7), 7.0, 9.6, 2.6, 'hipped'))
    p.append(part(s.box(14.5, 17.5, -4.0, 5.5), 0, 3.4))
    # The ground the building covers, from the imagery.
    o = s.ring([(-16.5, -3.6), (-3.5, -3.6), (-3.5, -11.0), (5.7, -11.0), (5.7, -21.0), (18.5, -21.0), (18.5, -4.0),
                (17.5, -4.0), (17.5, 5.5), (8.0, 5.5), (8.0, 24.5), (-16.5, 24.5), (-16.5, 17.0), (-21.5, 17.0),
                (-21.5, 3.0), (-16.5, 3.0)])
    # Its mark: the entrance front, the stack over the hipped roof and its dormers, two storeys, the porch roof below.
    mark = ['.....#.....',
            '...#####...',
            '..##.#.##..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '..#######..',
            '.#########.',
            '.#.#...#.#.',
            '###########']
    # The entrance front faces south over the forecourt: the camera looks north.
    return {'o': [o], 'p': p, 'v': 3.3, 'g': mark}
