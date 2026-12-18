"""Victorious Fatherland Liberation War Museum, Pyongyang (new building opened July 2013; architect not published).

The record's pin, and the footprint OpenStreetMap gives it (way 24898934, a 204 m block with a rear wing), are the
old museum building of 1974 on the north bank of the Potong. The museum that opened in 2013 stands about 300 m to the
south-south-west, across the river, at 39.04111, 125.73734, and is drawn there: a three-lobed white building whose
concave colonnaded front looks south-east over the plaza of the Victory statue, a round drum on each flank and a drum
on the roof; behind it the round panorama hall, and from that a covered bridge over the river to the round panorama
building of the old museum. The old 1974 block itself is not drawn.

Sources: Esri World Imagery (the plan: every position and plan dimension here is measured from it, at 0.46 m a pixel,
and moved about 6 m toward the plaza because the picture is taken obliquely from the south-east); one photograph of
the front from the plaza, behind the Victory statue (Wikimedia Commons, "Victorious Fatherland Liberation War Museum
- North Korea (10335065963).jpg"); the Wikipedia article (the building across the river with the panorama hall). No
height is published. The heights are estimates from that photograph, scaled by the roof drum, which is 33 m across in
the aerial picture: front about 19 m, flank drums 21 m, roof drum to 24.5 m. The panorama hall (45 m across, which
fits the published 132 m round of its painting), the bridge and the old panorama building are seen only from above;
their heights are guesses.

`along` runs north-east with the front, from the left flank drum to the right; `out` runs south-east, from the
panorama hall (out = -89) through the roof drum (0, 0) to the front (out = 44 to 58) and the Victory statue.
"""
import math


def draw(h):
    s = h.site(47, 39.041112, 125.737335)
    part = h.part

    def arc(a, o, r, deg0, deg1, n=24):
        return [(a + r * math.cos(math.radians(deg0 + (deg1 - deg0) * i / n)),
                 o + r * math.sin(math.radians(deg0 + (deg1 - deg0) * i / n))) for i in range(n + 1)]

    # The front is a piece of a circle about a point by the Victory statue.
    fa, fo, fr = 0, 109.0, 65.5
    half = math.degrees(math.asin(41 / fr))

    def front(radius, a_max, n=16):
        t = math.degrees(math.asin(a_max / radius))
        return arc(fa, fo, radius, -90 + t, -90 - t, n)          # from the right end to the left

    # The right half of the body, from the neck behind to the right flank drum; the left half mirrors it.
    side = [(18, -55), (18.5, -39), (21, -25), (30, -10.5), (42, 2), (50, 9.5)]
    lobe = arc(43, 27, 17, -75, 97, 16)
    right = side + lobe
    left = [(-a, o) for a, o in reversed(right)]
    body = right + front(69.0, 41) + left
    p = [part(s.ring(body), 0, 19.0)]
    # The front: a flush ground storey and attic, the colonnade between them set back between two piers.
    strip = lambda a_max, r_in: s.ring(front(fr, a_max) + list(reversed(front(r_in, a_max))))
    p.append(part(strip(41, 70), 0, 5.0))
    p.append(part(strip(41, 70), 14.5, 19.6))
    for sign in (1, -1):
        pier = arc(fa, fo, fr, -90 + sign * half, -90 + sign * half * 0.78, 4) + arc(fa, fo, 70, -90 + sign * half * 0.78, -90 + sign * half, 4)
        p.append(part(s.ring(pier), 0, 19.6))
    # The flank drums, a little above the roof, and the drum on the roof under its low cone.
    for sign in (1, -1):
        p.append(part(s.circle(sign * 43, 27, 17), 0, 21.0))
    p.append(part(s.circle(0, 0, 16.7), 19.0, 24.5, 1.2, 'cone'))
    # Behind: the neck and the round panorama hall.
    p.append(part(s.box(-12, 12, -72, -54), 0, 17.0))
    p.append(part(s.circle(0, -89, 23), 0, 24.0, 2.0, 'cone'))
    # The covered bridge to the old panorama building on the north bank: a gallery on piers, a pavilion at mid-river.
    ra, ro = 101.0, -210.0
    length = math.hypot(ra, ro + 89)
    da, do = ra / length, (ro + 89) / length                    # along the bridge
    na, no = -do, da                                            # across it

    def span(t0, t1, w):
        return s.ring([(t0 * da + w * na, -89 + t0 * do + w * no), (t1 * da + w * na, -89 + t1 * do + w * no),
                       (t1 * da - w * na, -89 + t1 * do - w * no), (t0 * da - w * na, -89 + t0 * do - w * no)])
    p.append(part(span(21, length - 21, 7), 4.0, 11.0))
    mid = length / 2
    p.append(part(span(mid - 8, mid + 8, 8.5), 4.0, 13.0))
    for t in (30, mid - 22, mid, mid + 22, length - 30):
        p.append(part(span(t - 2.5, t + 2.5, 6), 0, 4.0))
    # The old panorama building: a drum on a wider foot.
    p.append(part(s.circle(ra, ro, 26.5), 0, 7.0))
    p.append(part(s.circle(ra, ro, 23), 0, 20.0, 2.0, 'cone'))
    # The ground it covers, as one ring: the body, round the panorama hall, up the bridge, round the old drum and back.
    d = math.degrees(math.atan2(do, da))                        # the bridge's direction, as an angle in this frame
    w = math.degrees(math.asin(7 / 23))
    neck = math.degrees(math.acos(12 / 23))
    o = (right + front(fr, 41) + left + [(-12, -55)]
         + arc(0, -89, 23, 180 - neck, d + 360 - w, 20)
         + arc(ra, ro, 23, d + 180 + w, d + 180 + 360 - w, 40)
         + arc(0, -89, 23, d + w, neck, 12)
         + [(12, -55)])
    # Its mark: the colonnade between the two flank drums, the drum on the roof.
    mark = ['....###....',
            '##.#####.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the plaza of the Victory statue: the camera looks north-west at the front.
    return {'o': [s.ring(o)], 'p': p, 'v': 317, 'g': mark}
