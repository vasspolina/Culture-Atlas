"""State Hermitage Museum, St Petersburg: the Winter Palace (Bartolomeo Rastrelli, 1754 to 1762), the Small Hermitage
(Vallin de la Mothe and Felten, 1764 to 1775), the Old or Great Hermitage (Felten, 1771 to 1787), the Hermitage Theatre
(Quarenghi, 1783 to 1787) and the New Hermitage (Leo von Klenze, 1842 to 1851).

The mapped file held a 340 m2 building beside the pin, not the palace. The five buildings are separate relations in
OpenStreetMap (Winter Palace 69424, Small Hermitage 1067948, Great Hermitage 270634, New Hermitage 1202918, Hermitage
Theatre 1084724, the arch over the Winter Canal 8092295); their footprints were read from there and are written out
below in metres, corners within a metre. Published figures give the palace as about 215 by 140 m; its mapped footprint
measures about 225 m along the river and 180 m from the river front to the square front, risalits included, and the
mapped one is used because it is the one that sits on the street map.

Checked on 25 Dec 2026 against photographs on Wikimedia Commons: an aerial from over the Neva (2016), a drone
view from the south-west, the view from St Isaac's, street views of the square, the lanes and Millionnaya Street, and
frontal views from the river.
Heights: the palace stands 23.5 m, the published figure (OpenStreetMap has 22). The camera of the 2016 aerial was
worked out from the mapped corners and that height, which places the church dome, the corner turret and the bridges and
gives heights to 1 or 2 m: dome 43 m to its ball, Throne Hall wing 26.5 m to the eaves, New Hermitage 15.5 m with
corner towers and middle pavilions near 20.5 m. The river views give the Small Hermitage 23.5 m, the Old Hermitage
22.5 m, the theatre 23 m and the arch 16 m, scaled from the mapped widths. The hanging garden is at the main floor, two
storeys up, as Felten's own section shows; its 9.5 m is scaled from that section and the river front.
The photographs show the roofs, low hipped iron ones. Still estimated: the ridge heights (3 to 5 m above the eaves),
the porches (8 to 9 m), and the back of the theatre, where only the round end of the auditorium, the higher roof over
it and the low canal side are seen in part. The balustrades, statues and chimneys are left out.

`along` runs east-north-east with the river fronts, downstream of the palace towards the theatre; `out` runs
south-south-east, from the Neva (negative) to Palace Square and Millionnaya Street (positive). The pin is at 0, 0, on
the Small Hermitage.
"""

# The palace without its four porches, which are drawn apart because they are only one storey high.
WINTER = [
    [(-117.1, -68.4), (-76.7, -68.4), (-76.7, -74.3), (-17.3, -74.4), (-17.3, -65), (-9.9, -65), (-9.9, -27.8), (-17, -27.8), (-17, -20.4), (-54.1, -20.3), (-54.1, 0.2), (-10.9, 0.2), (-10.9, 25.2), (-52.6, 25.2), (-52.6, 45.7), (-15.7, 45.7), (-15.7, 52.9), (-10.4, 52.9), (-10.4, 89.5), (-17.3, 89.5), (-17.3, 95.9), (-37.8, 95.8), (-37.8, 99.9), (-77.2, 99.9), (-77.2, 96), (-89.1, 95.9), (-89.1, 104.2), (-165.6, 104.2), (-165.6, 96.3), (-178.9, 96.3), (-178.9, 100.9), (-218.1, 100.9), (-218.1, 96.2), (-233.2, 96.2), (-233.2, 64.3), (-210.9, 64.2), (-210.9, 54.9), (-214.2, 54.9), (-214.2, 37.4), (-210.9, 37.4), (-210.9, -10.8), (-214.3, -10.8), (-214.3, -27.7), (-210.9, -27.7), (-210.9, -36.1), (-234.1, -35.9), (-235, -74.9), (-180.1, -74.9), (-180.1, -68.3), (-139.7, -68.3)],
    # the great court, then the five small light courts
    [(-91.5, 80.1), (-164.3, 79.9), (-164.2, 52.9), (-179.6, 52.9), (-179.4, -26.6), (-164.2, -26.6), (-164.1, -43.3), (-138.3, -43.3), (-138.3, -30.4), (-118.5, -30.3), (-118.4, -42.9), (-92.3, -42.8), (-92.3, -27.2), (-76.4, -27.1), (-76.4, -14.4), (-84.2, -14.4), (-84.4, 39.5), (-76.2, 39.6), (-76.2, 52.7), (-91.4, 52.6)],
    [(-52.1, -60), (-25.4, -59.9), (-25.5, -35.2), (-52.2, -35.3)],
    [(-48.3, 62.5), (-29.7, 62.7), (-29.9, 81.5), (-48.5, 81.3)],
    [(-73.3, 62.6), (-60.9, 62.7), (-61.1, 80.9), (-73.5, 80.8)],
    [(-201.7, 75.8), (-186.1, 75.8), (-186.1, 66), (-201.7, 66.1)],
    [(-215.5, -52.9), (-193.7, -53.2), (-193.6, -44.2), (-215.4, -44)],
]
SMALL = [(31.7, -52.7), (29.5, -52.5), (29.8, 82.3), (-2.2, 82.4), (-2.5, -51.5), (-5, -51.5), (-5.1, -74.1), (31.1, -74.5)]
OLD = [(36.9, -73.3), (145.4, -73.4), (145.4, -45.6), (122.4, -45.6), (122.3, -50), (114.2, -50), (114.2, -54.7), (66.1, -54.7), (66.1, -50.5), (36.9, -50.5)]
NEW = [
    [(40.6, 51.2), (38.9, 51.2), (39.6, 72.6), (62.6, 72.2), (62.6, 69.1), (125.7, 67.9), (125.8, 70.8), (147.8, 70.4), (145.4, -45.6), (122.4, -45.6), (122.8, -17.7), (59.5, -16.5), (58.8, -50.5), (38.9, -50.5), (39.6, -15.7), (37.7, -15.7), (38.3, 16.7), (40, 16.7)],
    [(125.4, 51.6), (104.3, 52), (103.6, 15.8), (124.7, 15.4)],
    [(61.6, 16.4), (82.6, 16), (83.3, 52.6), (62.3, 53)],
]
NEW_SW = [(39.6, 72.6), (62.6, 72.2), (62.2, 50.7), (38.9, 51.2)]
NEW_SE = [(125.3, 44.7), (125.8, 70.8), (147.8, 70.4), (147.3, 44.2)]
THEATRE = [
    [(168.9, -45.9), (170.2, -46), (170.1, -57.5), (171.5, -63.6), (171.9, -70.7), (241.8, -70), (241.2, -24), (230, -24.2), (230, -29.5), (217.3, -29.7), (217.2, -23.3), (169.1, -23.8)],
    [(219.2, -45.6), (219.1, -32.7), (231.1, -32.6), (231.3, -45.4)],
]
ARCH = [(145.3, -57.2), (145.4, -45.6), (170.2, -46), (170.1, -57.5)]


def draw(h):
    s = h.site(53.9)
    part = h.part
    p = []

    def block(rings, base, top):
        p.append([[s.ring(r) for r in rings], base, top, 0, '', None, 0])

    def box(a0, a1, o0, o1, base, top, *roof):
        p.append(part(s.box(a0, a1, o0, o1), base, top, *roof))

    # The Winter Palace: one block to the cornice round its courts.
    winter = [s.ring(r) for r in WINTER]
    block(WINTER, 0, 23.5)
    # The porches: the Jordan entrance on the river, two on the square, one on the garden.
    box(-139.6, -117.1, -73.4, -68.3, 0, 8.0)
    box(-60.35, -53.65, 99.9, 106.5, 0, 9.0)
    box(-202.4, -194.9, 100.9, 107.6, 0, 9.0)
    box(-217.5, -210.9, 9.1, 17.5, 0, 9.0)
    # Its low iron roofs, range by range, clear of the courts.
    for a0, a1, o0, o1, rise in (
            (-180, -77, -68, -43.5, 4),                                     # river front, middle
            (-234, -180, -74.5, -54, 3.5), (-76.7, -17.5, -74, -60.5, 3),   # river front, the two ends
            (-52, -17.3, -35, -20.6, 2.5), (-76.2, -54.2, -60, -14.4, 3.5), # round the north-east court
            (-84.2, -54.3, -14.4, 39.5, 4.5),                               # east range
            (-210.7, -179.7, -27, 52.8, 4),                                 # west range
            (-210.7, -180, 53, 65.8, 2.5), (-233, -166, 76.2, 96, 3.5),     # south-west corner
            (-165.4, -89.3, 80.2, 104, 4),                                  # square front, middle
            (-89, -17.5, 82, 95.7, 3), (-52.4, -15.9, 46, 62.3, 3)):        # south-east corner, the church
        box(a0, a1, o0, o1, 23.5, 23.5 + rise, rise, 'hipped')
    # The cross roofs behind the pediments of the river front and the square front.
    box(-138.3, -118.5, -68.3, -30.4, 23.5, 27.5, 4.0, 'gabled')
    box(-138, -117, 80.1, 104.2, 23.5, 27.5, 4.0, 'gabled')
    # The wing of the great Throne Hall, higher than the rest, between the two open courts on the lane.
    box(-54.1, -10.9, 0.2, 25.2, 23.5, 30.5, 4.0, 'gabled')
    # The palace church: a wide green dome on the roof, a white lantern on that, the gilded onion on top.
    p.append(part(s.circle(-32, 54.3, 5.8, 20), 23.5, 31.5, 8.0, 'dome'))
    p.append(part(s.circle(-32, 54.3, 2.3, 12), 30.5, 35.0))
    p.append(part(s.circle(-32, 54.3, 2.9, 16), 35.0, 43.0, 8.0, 'onion'))
    # The turret of the small church at the river end of the garden front, and the glass dome of the rotunda.
    p.append(part(s.circle(-228.5, -42, 4.2, 8), 23.5, 29.5))
    p.append(part(s.circle(-228.5, -42, 4.6, 16), 29.5, 33.0, 3.5, 'dome'))
    p.append(part(s.circle(-189.5, -34, 4.5, 16), 23.5, 26.0, 1.5, 'dome'))

    # The Small Hermitage: two pavilions, river and street, joined by two galleries beside the hanging garden.
    box(-5, 31.4, -74.3, -52, 0, 26.5, 3.0, 'hipped')
    box(-2.2, 29.8, 63, 82.3, 0, 24.5, 2.5, 'hipped')
    box(-2.2, 29.8, 56, 63, 0, 17.5)
    box(-2.4, 5.6, -52, 56, 0, 19.0, 1.5, 'gabled')
    box(21.2, 29.7, -52, 56, 0, 19.0, 1.5, 'gabled')
    box(5.6, 21.2, -52, 56, 0, 9.5)
    # The covered bridges that join it to the palace on one side and the Old and New Hermitage on the other.
    for a0, a1, o0, o1 in ((-9.9, -5, -63, -57), (31, 37, -69, -62), (-10.9, -2.4, 5, 12), (29.7, 38.2, 5, 12),
                           (-10.4, -2.2, 58, 64), (29.8, 39.3, 58, 64)):
        box(a0, a1, o0, o1, 6.0, 15.5)

    # The Old (Great) Hermitage along the embankment.
    block([OLD], 0, 22.5)
    box(37, 145.3, -73.3, -50.7, 22.5, 26.0, 3.5, 'hipped')
    # The New Hermitage behind it, round its courts: two storeys, with gabled roofs.
    block(NEW, 0, 15.5)
    for a0, a1, o0, o1 in ((62.6, 125.5, 52.8, 67.9), (39.8, 61.4, 16.7, 51), (125.5, 146.8, 14.8, 44.3),
                           (39.3, 58.8, -50.5, -16), (122.8, 145.7, -45.5, -16.8), (83.2, 103.8, 15.2, 53)):
        box(a0, a1, o0, o1, 15.5, 18.5, 3.0, 'gabled')
    # The corner towers on the street, and the middle range: a pavilion with a pediment at each end, the skylit halls between.
    for r in (NEW_SW, NEW_SE):
        p.append(part(s.ring(r), 15.5, 24.0, 3.5, 'hipped'))
    box(38, 56, -16, 16.5, 15.5, 23.0, 2.5, 'gabled')
    box(125, 146.3, -14, 12.3, 15.5, 23.0, 2.5, 'gabled')
    box(56, 125, -9.4, 7.6, 15.5, 20.5, 2.0, 'gabled')
    # The portico of the atlantes on Millionnaya Street.
    box(84, 105, 68, 77, 0, 9.0)

    # The arch over the Winter Canal, and the Hermitage Theatre beyond it: the front on the river, the round end of the
    # auditorium behind it with the higher roof running back from it, and the low parts on the canal and the court.
    p.append(part(s.ring(ARCH), 6.0, 18.5, 2.5, 'gabled'))
    block(THEATRE, 0, 12.5)
    box(171.9, 241.7, -70.6, -57, 12.5, 26.5, 3.5, 'hipped')
    p.append(part(s.circle(184, -45, 12.5, 24), 12.5, 27.0, 4.0, 'cone'))
    box(184, 218, -57.3, -32.7, 12.5, 27.5, 4.5, 'gabled')

    porches = [s.box(-139.6, -117.1, -73.4, -68.3), s.box(-60.35, -53.65, 99.9, 106.5), s.box(-202.4, -194.9, 100.9, 107.6), s.box(-217.5, -210.9, 9.1, 17.5)]
    outline = winter + porches + [s.ring(SMALL), s.ring(OLD)] + [s.ring(r) for r in NEW] + [s.ring(r) for r in THEATRE] + [s.ring(ARCH)]
    # Its mark: the square front of the Winter Palace, statues along the roof, the three gateways, the church dome.
    mark = ['.........#.',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####.#.####']
    # Seen from Palace Square, looking north-north-west at the palace's south front.
    return {'o': outline, 'p': p, 'v': 324, 'g': mark}
