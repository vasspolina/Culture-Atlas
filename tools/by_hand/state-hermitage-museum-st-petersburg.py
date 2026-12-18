"""State Hermitage Museum, St Petersburg: the Winter Palace (Bartolomeo Rastrelli, 1754 to 1762), the Small Hermitage
(Vallin de la Mothe and Felten, 1764 to 1775), the Old or Great Hermitage (Felten, 1771 to 1787), the Hermitage Theatre
(Quarenghi, 1783 to 1787) and the New Hermitage (Leo von Klenze, 1842 to 1851).

The mapped file held a 340 m2 building beside the pin, not the palace. The five buildings are separate relations in
OpenStreetMap (Winter Palace 69424, Small Hermitage 1067948, Great Hermitage 270634, New Hermitage 1202918, Hermitage
Theatre 1084724, the arch over the Winter Canal 8092295); their footprints were read from there and are written out
below in metres, corners within a metre. OpenStreetMap gives one height, 22 m for the Winter Palace, which is also the
published height to the cornice (about 30 m with the roof statues); every other height here is an estimate from
memory of the buildings (no photograph was compared when this was drawn) and from the storeys mapped:
the Small Hermitage's pavilions 20 to 21 m, its galleries 14 m and the hanging garden between them on a 7 m deck; the
Old Hermitage 21 m; the New Hermitage 18 m with its corner pavilions and middle range at 22 m and the portico of the
atlantes 9 m; the theatre 19 m. The gilded dome of the palace church is placed by eye near the south-east corner.
Published figures give the palace as about 215 by 140 m; its mapped footprint measures about 225 m along the river
and 180 m from the river front to the square front, risalits included, and the mapped one is used because it is the
one that sits on the street map.

`along` runs east-north-east with the river fronts, downstream of the palace towards the theatre; `out` runs
south-south-east, from the Neva (negative) to Palace Square and Millionnaya Street (positive). The pin is at 0, 0, on
the Small Hermitage.
"""

WINTER = [
    [(-117.1, -68.4), (-76.7, -68.4), (-76.7, -74.3), (-17.3, -74.4), (-17.3, -65), (-9.9, -65), (-9.9, -27.8), (-17, -27.8), (-17, -20.4), (-54.1, -20.3), (-54.1, 0.2), (-10.9, 0.2), (-10.9, 25.2), (-52.6, 25.2), (-52.6, 45.7), (-15.7, 45.7), (-15.7, 52.9), (-10.4, 52.9), (-10.4, 89.5), (-17.3, 89.5), (-17.3, 95.9), (-37.8, 95.8), (-37.8, 99.9), (-53.7, 99.9), (-53.6, 106.5), (-60.3, 106.5), (-60.4, 99.9), (-77.2, 99.9), (-77.2, 96), (-89.1, 95.9), (-89.1, 104.2), (-165.6, 104.2), (-165.6, 96.3), (-178.9, 96.3), (-178.9, 100.9), (-194.9, 100.9), (-194.9, 107.6), (-202.4, 107.6), (-202.4, 100.9), (-218.1, 100.9), (-218.1, 96.2), (-233.2, 96.2), (-233.2, 64.3), (-210.9, 64.2), (-210.9, 54.9), (-214.2, 54.9), (-214.2, 37.4), (-210.9, 37.4), (-210.9, 17.4), (-217.4, 17.6), (-217.6, 9.1), (-210.9, 9.1), (-210.9, -10.8), (-214.3, -10.8), (-214.3, -27.7), (-210.9, -27.7), (-210.9, -36.1), (-234.1, -35.9), (-235, -74.9), (-180.1, -74.9), (-180.1, -68.3), (-139.7, -68.3), (-139.6, -73.4), (-117.1, -73.3)],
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
NEW_MID = [(38.3, 16.7), (37.7, -15.7), (55.6, -16), (55.8, -8.2), (124.2, -9.5), (124.1, -16.5), (140.1, -16.8), (140.2, -13.9), (146.1, -14), (146.6, 12), (140.3, 12.1), (140.3, 14.5), (125.2, 14.8), (125.1, 6.7), (56.3, 8.1), (56.4, 16.3)]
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

    # The Winter Palace: one block to the cornice round its court.
    winter = [s.ring(r) for r in WINTER]
    block(WINTER, 0, 22.0)
    # Its low iron roofs behind the balustrade, one range to each side of the court.
    for a0, a1, o0, o1 in ((-229, -15, -66, -46), (-229, -15, 83, 94), (-231, -183, -42, 62), (-74, -57, -24, 50)):
        p.append(part(s.box(a0, a1, o0, o1), 22.0, 25.5, 3.5, 'hipped'))
    # The middle of the square front, over the three gateways, and the middle of the river front, a little higher.
    p.append(part(s.box(-141, -114, 88, 104.2), 22.0, 26.0, 2.5, 'gabled'))
    p.append(part(s.box(-139.6, -117.1, -73.4, -60), 22.0, 25.0))
    # The church's gilded onion dome on its drum, by the south-east corner, and the small lantern of the lesser church.
    p.append(part(s.circle(-22, 74, 5.5, 16), 22.0, 30.0))
    p.append(part(s.circle(-22, 74, 5.5, 16), 30.0, 39.0, 9.0, 'onion'))
    p.append(part(s.circle(-205, 84, 3.2, 12), 22.0, 31.0, 4.0, 'dome'))

    # The Small Hermitage: two pavilions, river and street, joined by two galleries beside the hanging garden.
    p.append(part(s.box(-5, 31.4, -74.3, -52), 0, 21.0, 3.0, 'hipped'))
    p.append(part(s.box(-2.2, 29.8, 60, 82.3), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.box(-2.4, 5.6, -52, 60), 0, 14.0))
    p.append(part(s.box(21.2, 29.7, -52, 60), 0, 14.0))
    p.append(part(s.box(5.6, 21.2, -52, 60), 0, 7.0))
    # The covered bridges that join it to the palace and to the Old Hermitage.
    p.append(part(s.box(-9.9, -5, -63, -57), 6.0, 15.0))
    p.append(part(s.box(31, 37, -69, -62), 6.0, 15.0))

    # The Old (Great) Hermitage along the embankment.
    block([OLD], 0, 21.0)
    # The New Hermitage behind it, round two courts; corner pavilions on the street and the middle range stand higher.
    block(NEW, 0, 18.0)
    for r in (NEW_SW, NEW_SE):
        p.append(part(s.ring(r), 18.0, 23.0, 2.5, 'hipped'))
    block([NEW_MID], 18.0, 22.0)
    # The portico of the atlantes on Millionnaya Street.
    p.append(part(s.box(84, 105, 68, 77), 0, 9.0))

    # The arch over the Winter Canal, and the Hermitage Theatre beyond it.
    p.append(part(s.ring(ARCH), 8.0, 17.0, 2.0, 'gabled'))
    block(THEATRE, 0, 19.0)
    p.append(part(s.box(184, 228, -68, -48), 19.0, 23.0, 3.0, 'hipped'))

    outline = winter + [s.ring(SMALL), s.ring(OLD)] + [s.ring(r) for r in NEW] + [s.ring(r) for r in THEATRE] + [s.ring(ARCH)]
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
