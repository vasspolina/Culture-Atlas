"""Apartheid Museum, Northern Parkway and Gold Reef Road, Johannesburg (2001; a consortium of GAPP Architects, Mashabane
Rose Associates, Britz Roodt and Linda Mvusi Architects).

There is no mapped file. Sources: OpenStreetMap (the museum's grounds, way 122486194, and the untagged buildings inside
them), Esri World Imagery at zoom 19, and the photographs on Wikimedia Commons ("Category:Apartheid Museum": the brick
wall with the name seen from the car park, the seven pillars and the concrete box over the pool, the turnstiles, the
ramp between the gabion wall and a plastered wall, the stone-walled building at the gate). Written accounts (Places
Journal, smfnews) give the route: two turnstile gates, a ramp that rises to a landscaped roof behind a high wall, the
pillars at the top, then steps down into a long, partly buried spine of galleries, ending in a round hall.

What is drawn: the entrance range and the walled ramp along the car park on the northeast, as OpenStreetMap outlines it
(way 1506483478); the gallery spine, about 130 m long and 17 m deep, in the outline of way 768780244 and the imagery;
the pool, the raised concrete box and the seven pillars at the spine's northeast end, where the imagery shows a
pale square of water, a dark square roof and the pillars' long shadows; the round final hall at the southwest end
(the white disc in the imagery); and two buildings the imagery shows inside the grounds whose use is unknown: the
trapezoid with solar panels on the west (way 1506484022) and a low sloping roof north of the spine.
No height is published. All heights are estimates from the photographs: the brick wall about 5.5 m (against a van and
cars), the box about 9.5 m and lifted about a metre over the water, the pillars about 12 m, the spine's landscaped roof
about 4.5 m above the ground on its north side, the round hall about 6 m. Plan sizes come from the imagery and
OpenStreetMap (within a metre or two).

Two frames: `s` (bearing 62) has `along` running with the gallery spine from its southwest end to the northeast,
`out` towards Northern Parkway (south-southeast); the pin is at along 0, out 0, on the shaped lawn north of the spine,
about 70 m from the spine's middle. `r` (bearing 162) runs down the entrance range from its north end at the car park
(along 0) south to the pillars; `out` there runs west, away from the car park.
"""


def draw(h):
    part = h.part
    s = h.site(62, -26.23754, 28.00847)
    r = h.site(162, -26.237048, 28.008868)
    p = []

    # The gallery spine: flat landscaped roof, the pool court left open at its northeast end.
    spine = s.ring([(-68, 61.5), (38, 60.5), (38, 80), (-68, 77.5)])
    p.append(part(spine, 0, 4.5, 0, 'flat'))
    # Its northeast end block, either side of the raised box.
    p.append(part(s.box(47, 60, 53, 63), 0, 4.5, 0, 'flat'))
    p.append(part(s.box(47, 60, 75, 87), 0, 5.0, 0, 'flat'))
    # The concrete box, lifted over the water on a recessed base.
    p.append(part(s.box(50.5, 57, 65, 73), 0, 1.2, 0, 'flat'))
    p.append(part(s.box(48, 59, 63, 75), 1.2, 9.5, 0, 'flat'))
    # A low rim round the pool (the court itself is water).
    p.append(part(s.box(38, 47, 77, 78.5), 0, 1.2, 0, 'flat'))
    # The seven pillars of the constitution, in a row beside the pool, facing the lawn.
    for a in (29, 32, 34.5, 37.5, 40, 43, 45.5):
        p.append(part(s.box(a, a + 1.1, 55.5, 56.7), 0, 12.0, 0, 'flat'))

    # The entrance range: the turnstile block at the car park, brick with a taller plastered part.
    p.append(part(r.box(0, 16, -5.3, 5.3), 0, 5.5, 0, 'flat'))
    p.append(part(r.box(4, 13, 0.5, 5.3), 5.5, 7.5, 0, 'flat'))
    # Then the ramp: a plastered range on the west, the gabion wall on the car park side, the floor rising between.
    p.append(part(r.ring([(16, 1.5), (47.2, 1.5), (47.2, 5.3), (16, 5.3)]), 0, 6.0, 0, 'flat'))
    p.append(part(r.box(16, 85, -6.0, -4.8), 0, 6.5, 0, 'flat'))
    z = 0.3
    for a0 in range(16, 85, 10):
        a1 = min(a0 + 10, 85)
        o1 = 1.5 if a0 < 47 else 5.3
        p.append(part(r.box(a0, a1, -4.8, o1), 0, z, 0, 'flat'))
        z = round(z + 0.6, 1)
    # The stone-walled building beside the top of the ramp (OpenStreetMap way 1506483479).
    p.append(part(r.box(56.9, 67, -4.8, -1.3), 0, 4.0, 0, 'flat'))

    # The round final hall at the far end of the spine.
    p.append(part(s.circle(-83, 64.5, 5.5, 28), 0, 6.0, 0, 'flat'))
    # The trapezoid building with solar panels (way 1506484022) and the low sloping roof north of the spine.
    trap = s.ring([(-50.0, 6.6), (-73.1, 28.8), (-77.3, 44.1), (-58.4, 49.3), (-48.6, 13.8), (-46.8, 12.0), (-45.6, 7.8)])
    p.append(part(trap, 0, 6.0, 0, 'flat'))
    p.append(part(s.box(-45, -17, 41, 49), 0, 3.0, 0, 'flat'))

    o = [spine, s.box(38, 60, 53, 87), r.box(0, 85, -6.0, 5.3), s.circle(-83, 64.5, 5.5, 28), trap, s.box(-45, -17, 41, 49)]
    # Its mark: the pillars of uneven height before the box, above the long low wall.
    mark = ['....#.....#',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#####.#',
            '#.#.#####.#',
            '###########',
            '###########']
    # Seen from the lawn, looking south-southeast at the pillars, the box and the spine, the ramp's wall on the left.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
