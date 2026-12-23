"""Kim Won Gyun University of Music (the former Pyongyang Conservatory), Munsu, Taedonggang District, Pyongyang
(campus rebuilt and reopened 30 June 2006; architect not published).

Two buildings of the campus are drawn, the pair the one published outside view shows: the nine-storey main building,
a thin white slab whose west front carries a parapet that sweeps up to both ends, with a flat entrance canopy at its
middle; and the concert hall south-west of it, a low stepped block with the hall's box rising out of its roof.
Sources: one Rodong Sinmun photograph (reproduced by Daily NK, January 2024) taken from the west-south-west, showing
the slab's west front and south end and the hall's west front; Esri World Imagery (an oblique aerial, seen from the
south-west) for the plans, the canopy, the hall's roof box and its south porch. The east sides were seen only from
above. OpenStreetMap names the campus (way 1010448847, wikidata Q114880147) and maps both footprints, which agree
with the aerial: way 657283461 (the slab, 61 by 15 m, tagged 8 levels) and way 657283460 (the hall, about 50 by 61 m).
Published (KCNA, 2006): a nine-storied main building, a concert hall of 800 seats, a five-hectare site. Nine rows of
windows are counted in the photograph. No height is published: the slab's 31.5 m roof is nine storeys at 3.5 m, the
3 m rise of the parapet, the roof house, the canopy and every height of the hall are read off the photograph against
those storeys. The record's pin lies about 80 m east-north-east, on the seven-storey teaching block, which is not
drawn. The frame stands at the middle of the slab: `along` runs with its length, to the north-north-east (bearing
11.3); `out` runs east-south-east, so the west front is at out = -9 and the hall's front at out = -53.
"""


def draw(h):
    s = h.site(11.3, 39.040773, 125.785074)
    part = h.part
    p = []

    # The main building: a slab of nine storeys.
    A0, A1, W, E = -29.0, 32.3, -9.0, 5.6
    ROOF, RISE = 31.5, 3.0
    mid, half = (A0 + A1) / 2, (A1 - A0) / 2
    p.append(part(s.box(A0, A1, W, E), 0, ROOF))
    # The parapet of the west front, lowest at the middle and sweeping up to the ends, in steps.
    n = 14
    for i in range(n):
        a0, a1 = A0 + (A1 - A0) * i / n, A0 + (A1 - A0) * (i + 1) / n
        t = abs((a0 + a1) / 2 - mid) / half
        p.append(part(s.box(a0, a1, W, W + 2.0), ROOF, round(ROOF + 0.4 + RISE * t * t, 2)))
    # The end walls, as high as the corners of the parapet.
    p.append(part(s.box(A0, A0 + 1.5, W, E), ROOF, ROOF + RISE))
    p.append(part(s.box(A1 - 1.5, A1, W, E), ROOF, ROOF + RISE))
    # The roof house behind the middle of the parapet.
    p.append(part(s.box(-3.0, 6.0, -2.0, 5.0), ROOF, ROOF + 3.0))
    # The entrance canopy on the west front.
    p.append(part(s.box(mid - 9.5, mid + 9.5, -25.0, W), 0, 5.0))

    # The concert hall: a low block, a shallow tier set back on it, and the box of the hall above.
    HA0, HA1, HW, HE = -91.0, -43.0, -53.0, 8.0
    p.append(part(s.box(HA0, HA1, HW, HE), 0, 10.5))
    p.append(part(s.box(HA0 + 3.0, HA1 - 3.0, HW + 3.0, HE - 3.0), 10.5, 12.5))
    p.append(part(s.box(-84.0, -49.0, -42.0, 1.0), 12.5, 17.5))
    # Its porch on the south side.
    p.append(part(s.box(-100.0, HA0, -26.0, -14.0), 0, 4.0))

    o = [s.ring([(A0, W), (mid - 9.5, W), (mid - 9.5, -25.0), (mid + 9.5, -25.0), (mid + 9.5, W), (A1, W), (A1, E),
                 (A0, E)]),
         s.ring([(HA0, HW), (HA1, HW), (HA1, HE), (HA0, HE), (HA0, -14.0), (-100.0, -14.0), (-100.0, -26.0),
                 (HA0, -26.0)])]
    # Its mark: the slab with its swept parapet and the glass bay over the door, the hall low beside it.
    mark = ['#.....#....',
            '##...##....',
            '#######....',
            '#######....',
            '##...##....',
            '##...##....',
            '##...##..##',
            '##...######',
            '##...######',
            '#######.#.#',
            '###########']
    # Both fronts face west-north-west, so the camera looks east-south-east.
    return {'o': o, 'p': p, 'v': 101, 'g': mark}
