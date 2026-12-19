"""Liljevalchs konsthall, Djurgårdsvägen 60, Djurgården, Stockholm (Carl Bergsten, 1913-1916; Liljevalchs+ by
Wingårdh Arkitektkontor with Ingegerd Råman, 2017-2021).

Sources: the 1916 ground plan and photographs on Wikimedia Commons ("Liljevalchs konsthall plan 1916.jpg",
"Liljevalchs konsthall 2008.jpg" from the north, "... 2016.jpg" from the west, "... 2007 2.jpg" of the garden
portico), Christoffer Grimshorn's photographs of Liljevalchs+ (ArchDaily), Esri aerial imagery, and OpenStreetMap
(ways 33114705, the 1916 hall, and 1038033561, Liljevalchs+ with height 16.5 m, both outlines kept as mapped; node
Bågskytten for the column). Published: the 12 m granite column under Carl Milles's Bågskytten (1919), the 8.5 m
ceiling of the sculpture hall, Liljevalchs+ at three storeys with 166 roof lanterns. Estimated from the photographs:
the tall north block at 14 m, the long galleries' walls at 9.5 m with glazed roofs to 11.5 m, the three hipped
roofs over the central halls to 13 m, the garden portico at 8 m, the statue at 2.5 m, Liljevalchs+'s walls at
13.1 m under a lantern crown to the mapped 16.5 m. The 166 lanterns (about 14 by 12) are drawn as 14 ridges
across the roof, so the crenellated edge shows from the long sides.

`along` runs north-northwest (bearing 337) up Djurgårdsvägen from the hall's southeast corner; `out` runs to its
right, toward the street: the street front is at out = 0, the west wall at out = -32.4, the garden (south) end at
along = 0, the north end at along = 54 to 59. Liljevalchs+ stands west of the hall, out = -35 to -59.
"""


def draw(h):
    s = h.site(337, 59.3253475, 18.0965495)
    part = h.part
    p = []

    def osm(pts):
        r = [[round(x, 6), round(y, 6)] for x, y in pts]
        return r + [r[0]]

    # The 1916 hall as OpenStreetMap outlines it, with the entrance court cut out of its northeast corner.
    hall = osm([(18.0965495, 59.3253475), (18.0960432, 59.3252425), (18.0960233, 59.3252381), (18.0957666, 59.3255437),
                (18.0956177, 59.3257209), (18.0960202, 59.3258028), (18.0960492, 59.3257681), (18.096109, 59.3257821),
                (18.0961737, 59.3257952)])
    p.append(part(hall, 0, 9.5))
    # The long galleries down each side, under glazed pitched roofs.
    p.append(part(s.box(0.3, 44.5, -8.0, 0), 9.5, 11.5, 2.0, 'gabled'))
    p.append(part(s.box(0.5, 44.5, -32.4, -24.5), 9.5, 11.5, 2.0, 'gabled'))
    # The middle row: the garden room and the two central halls, each under a hipped copper roof.
    for a0, a1 in ((3.0, 15.5), (16.0, 29.5), (30.0, 43.5)):
        p.append(part(s.box(a0, a1, -23.5, -9.0), 0, 13.0, 3.0, 'hipped'))
    # The sculpture hall: the tall north block with its band of clerestory windows, flat-roofed.
    p.append(part(s.ring([(44.5, -7.9), (58.4, -7.9), (58.9, -32.4), (44.5, -32.4)]), 0, 14.0))
    # The entrance wing in the northeast corner, on the court with the column.
    p.append(part(s.box(44.5, 54.2, -7.9, 0), 9.5, 11.0, 1.5, 'hipped'))
    # The portico onto the garden at the south end, on its broad steps.
    p.append(part(s.box(-3.5, 0.4, -25.0, -8.5), 0, 8.0))
    p.append(part(s.box(-6.0, -3.5, -26.0, -7.5), 0, 0.9))
    # Bågskytten: a 12 m granite column on its plinth, the archer on top.
    ca, co = 62.1, 3.4
    p.append(part(s.box(ca - 0.9, ca + 0.9, co - 0.9, co + 0.9), 0, 1.2))
    p.append(part(s.circle(ca, co, 0.5, 16), 1.2, 12.0))
    p.append(part(s.box(ca - 0.35, ca + 0.35, co - 0.35, co + 0.35), 12.0, 14.5))

    # Liljevalchs+: a concrete box set with glass bottle bottoms, crowned by rows of roof lanterns.
    plus = osm([(18.0957553, 59.3254835), (18.0960128, 59.3251926), (18.0956355, 59.3251056), (18.095378, 59.3253966)])
    p.append(part(plus, 0, 13.1))
    pa0, pa1, po0, po1 = -4.2, 31.3, -58.7, -35.2
    n = 14
    pitch = (pa1 - pa0) / n
    for i in range(n):
        a = pa0 + i * pitch
        p.append(part(s.box(a + 0.35, a + pitch - 0.35, po0, po1), 13.1, 16.5, 1.2, 'hipped'))

    # The ground: the hall with its portico, and Liljevalchs+.
    porch = s.box(-3.5, 0.4, -25.0, -8.5)
    o = [hall, porch, plus]
    # Its mark: the tall sculpture hall with its window band, the lower galleries, and the column with the archer.
    mark = ['#..........',
            '#..........',
            '#..........',
            '#.#####....',
            '#.#.#.#....',
            '#.#####....',
            '#.#####....',
            '#.#########',
            '#.#########',
            '#.#########',
            '###########']
    # Seen from Djurgårdsvägen at the northeast: the column, the tall north block and the street front.
    return {'o': o, 'p': p, 'v': 210, 'g': mark}
