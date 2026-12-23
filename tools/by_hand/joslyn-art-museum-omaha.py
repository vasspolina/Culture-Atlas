"""Joslyn Art Museum, 2200 Dodge Street, Omaha, Nebraska: the Joslyn Memorial (John and Alan McDonald, 1928-31, Art
Deco in Georgia Pink marble), the Walter and Suzanne Scott Pavilion (Foster and Partners, 1994, same marble, joined by
a glass atrium) and the Rhonda and Howard Hawks Pavilion (Snohetta with Alley Poyner Macchietto, opened September 2024).

Sources: OpenStreetMap way 256985023 "Joslyn Art Museum" (the whole outline) and its building parts 1434972570
"Joslyn Building", 1434972571 "Scott Pavillion" and 1434972572 "Hawks Pavillion" (no heights), all square with the
Omaha street grid. Photographs seen: three on Mark Sullivan's Bluffton University Joslyn pages, the east front from the
lawn with the Foster wing to the right (north), the east portico close up, and the south side along Dodge Street.
Published: the main entrance is the east portico (joslyn.org), the Hawks Pavilion is two storeys with a glazed ground
floor, and its cantilever over the north entrance is 163 ft wide (wind study). Estimated from the east-front photograph,
scaled to the 50 m mapped width of the east facade: wings about 15 m, the raised central portico block about 19 m with
a low gable, the Foster block about 14.5 m, the glass atrium about 13 m, steps and terrace about 2.5 m. The Hawks
Pavilion's heights (about 5 m glass ground floor, upper body to about 12 m, rising toward the north) are estimates from
its description: a curving low-slung volume that twists upward and seems to float on granite garden walls. The west end
setbacks follow the mapped outline; their heights are estimated from the south-side photograph.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The building's axis runs east-west at
north = -19.5 m.
"""

# Mapped rings in metres (east, north) from the pin, from the OpenStreetMap ways named above.
JOSLYN = [(-31, 6), (-43, 6), (-43, -5), (-49, -5), (-49, -10), (-53, -10), (-53, -29), (-49, -29), (-49, -33),
          (-44, -33), (-44, -44), (44, -44), (44, -33), (49, -33), (49, -28), (47, -28), (47, -12), (49, -12),
          (49, -6), (43, -6), (43, 6)]
SCOTT = [(43, 6), (43, 13), (44, 45), (-24, 45), (-24, 14), (-31, 14), (-31, 6)]
HAWKS = [(43, 6), (43, 13), (46, 13), (48, 14), (50, 15), (52, 16), (54, 19), (55, 21), (55, 24), (55, 54),
         (101, 54), (101, 29), (99, 21), (93, 14), (86, 11), (71, 5)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    p = []
    # The 1931 Memorial: the long body, wings at about 15 m.
    p.append(part(ring(JOSLYN), 0, 15))
    # West end: setback blocks lower than the body, as on the south side.
    p.append(part(box(-53, -44, -29, -10), 0, 11))
    p.append(part(box(-49, -44, -33, -5), 0, 12.5))
    # Raised central block of the east front around the portico, with its low gable.
    p.append(part(box(30, 49, -33, -6), 15, 19))
    p.append(part(box(30, 47, -29, -10), 19, 20.5, 1.5, 'gabled'))
    # The pylons either side of the recessed portico stand 2 m forward of it.
    p.append(part(box(47, 49, -33, -28), 0, 19))
    p.append(part(box(47, 49, -12, -6), 0, 19))
    # Skylit roof over the fountain court in the middle.
    p.append(part(box(-10, 10, -27, -12), 15, 17, 2, 'hipped'))
    # Two small skylight lanterns over the wings, seen behind the east front.
    p.append(part(box(5, 15, -42, -36), 15, 16.5, 1.5, 'hipped'))
    p.append(part(box(5, 15, -3, 3), 15, 16.5, 1.5, 'hipped'))
    # Broad steps and terrace before the east portico.
    p.append(part(box(49, 52, -31, -8), 0, 2.5))
    p.append(part(box(52, 55, -29, -10), 0, 1.6))
    p.append(part(box(55, 58, -29, -10), 0, 0.8))

    # Glass atrium joining the Memorial and the Foster wing.
    p.append(part(box(-24, 43, 6, 14), 0, 13))
    p.append(part(box(-31, -24, 6, 14), 0, 13))
    # Scott Pavilion (Foster, 1994): a plain marble block.
    p.append(part(ring([(43.2, 14), (44, 45), (-24, 45), (-24, 14)]), 0, 14.5))

    # Hawks Pavilion (Snohetta, 2024): glazed ground floor set back under a curving upper body.
    p.append(part(ring([(47, 16), (53, 21), (58, 27), (58, 51), (98, 51), (98, 30), (92, 18), (80, 13), (60, 10), (47, 10)]), 0, 5))
    p.append(part(ring(HAWKS), 5, 10.5))
    p.append(part(ring([(46, 9), (52, 17), (57, 23), (57, 54), (101, 54), (101, 29), (99, 21), (93, 14), (86, 11), (71, 6)]), 10.5, 11.5))
    p.append(part(ring([(60, 24), (60, 54), (101, 54), (101, 30), (97, 22), (88, 16), (72, 14)]), 11.5, 12.5))
    p.append(part(ring([(70, 33), (70, 54), (101, 54), (101, 34)]), 12.5, 13.5))

    o = [ring(JOSLYN), ring(SCOTT), ring(HAWKS)]
    # The east front: the raised portico block with its four columns between the pylons, wings either side, the steps.
    mark = ['...#####...',
            '.#########.',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '.#########.',
            '###########']
    # Looking west at the east portico.
    return {'o': o, 'p': p, 'v': 270, 'g': mark}
