"""Photography Seoul Museum of Art (Photo SeMA), 68 Madeul-ro 13-gil, Changdong, Dobong-gu (Mladen Jadric, Vienna,
with Yun Geun-ju; competition 2019, opened 29 May 2025).

Sources: OpenStreetMap way 474937197 (named 서울시립사진미술관), whose outline is the building's plan, about 29 by 34 m
with a small step at the south-east corner; Seoul Mediahub photographs of June 2025 (the south front from across the
street, with the Seoul Robot and AI Science Museum's white dome to the east, and the south-west corner from the garden).
Published: two floors below ground and four above, 7,048 m2. Estimated from the photographs: the dark slatted box
about 21 m tall; its underside, over the glazed lobby, sweeping up along the south front from about 4 m at the west end
to about 12 m at the east end; the box cut back over the stepped seating at the south-west corner. The fourth-floor
courtyard inside the box is left out (seen only from inside). `along` runs east-north-east along the south front from
its south-west corner; `out` runs south, so the front is at out = 0 and the north side at out = -33.7.
"""


def draw(h):
    s = h.site(75, 37.6553511, 127.0487434)
    part = h.part
    plan = [(0, 0), (26.8, 0.4), (26.4, -7.7), (31.1, -8.4), (29.1, -33.5), (0.3, -33.7)]
    top, under = 21.0, 12.0
    p = []
    # The core under the box: the plan less a 5 m strip along the south front and a 4 m strip along the west side.
    p.append(part(s.ring([(4, -5), (26.6, -4.6), (26.4, -7.7), (31.1, -8.4), (29.1, -33.5), (4.3, -33.6)]), 0, under))
    # The glazed lobby set back under the overhang of the south front.
    p.append(part(s.box(6, 26.6, -5, -2.5), 0, 5.0))
    # The underside of the box over the south front: rises from 4 m at the west end to 12 m at the east end.
    n = 6
    for i in range(n):
        a0, a1 = 26.7 * i / n, 26.7 * (i + 1) / n
        base = 4.0 + (under - 4.0) * (i + 0.5) / n
        p.append(part(s.box(a0, a1, -5, 0.2), round(base, 1), under))
    # The west side: the box comes down to the ground at the north end and is cut back over the seating at the south.
    m = 4
    for i in range(m):
        o0, o1 = -33.7 + 28.7 * i / m, -33.7 + 28.7 * (i + 1) / m
        base = 4.0 * (i + 0.5) / m
        p.append(part(s.box(0.15, 4, o0, o1), round(base, 1), under))
    # The box: dark horizontal slats on every side, flat roof.
    p.append(part(s.ring(plan), under, top, 0, 'flat'))
    return {
        'o': [s.ring(plan)],
        'p': p,
        'v': 345,
        'g': [
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '##########.',
            '#######...#',
            '####......#',
            '#.........#',
            '###########',
        ],
    }
