"""National Museum in Gdansk (Muzeum Narodowe w Gdansku), ul. Torunska 1: the former Franciscan friary, of the 15th and
early 16th centuries, partly restored and enlarged for the museum in 1867 to 1872 and restored again in 1946 to 1956
(web search summaries of the museum's published history). Brick wings under steep tiled roofs round a court, closed on
the north by the friary church of the Holy Trinity, which is not the museum and is left out, as is the lean-to against it
(way 292830559), whose use no source gave.

Sources: OpenStreetMap ways 60064063 and 292830556 with their parts 746920551 to 746920554, whose plan and
heights are used (wings 19 m to the ridge with a 10 m roof, east wing 21 m, the taller cross wing at the entrance 20 m
with a 6 m roof); three Flickr photographs (the south front from the park,
the entrance corner, the church's west front) and Esri World Imagery from above, which shows the same roofs and ridges.
The heights are OpenStreetMap's, not a survey; the photographs agree with their proportions. Estimated: the stepped
gables at the west end of the south wing and the east end of the cross wing, seen in the entrance photograph and from
above, and the buttress with its pinnacle at the south-west corner. The east side was seen only from above.

Points are metres east and north of the record's pin, which is on the building.
"""


def draw(h):
    s = h.site(0)
    ring = lambda pts: s.ring([(n, e) for e, n in pts])
    part = h.part
    west = ring([(-13.9, -.4), (1.6, -6.1), (12.9, 32.0), (-1.1, 38.8)])
    south = ring([(-17.0, -7.6), (21.7, -22.3), (27.0, -6.8), (-11.5, 7.2)])
    east = ring([(27.0, -6.8), (42.0, -12.3), (55.2, 22.0), (41.9, 27.9)])
    corner = ring([(20.3, -26.6), (29.4, -29.9), (36.1, -10.2), (27.0, -6.8)])
    arm = ring([(30.8, -25.8), (45.1, -30.8), (51.0, -15.6), (36.1, -10.2)])
    p = [part(west, 0, 19, 10, 'gabled'), part(south, 0, 19, 10, 'gabled'), part(east, 0, 21, 10, 'gabled'),
         part(corner, 0, 20, 6, 'gabled'), part(arm, 0, 19, 10, 'gabled')]

    def gable(x0, y0, x1, y1, base, top, steps=4):
        """A stepped brick gable, a metre thick, standing on the line from (x0, y0) to (x1, y1)."""
        dx, dy = x1 - x0, y1 - y0
        d = (dx * dx + dy * dy) ** .5
        nx, ny = dy / d * .5, -dx / d * .5
        for i in range(steps):
            t = i * .5 / steps
            a, b = (x0 + dx * t, y0 + dy * t), (x1 - dx * t, y1 - dy * t)
            z0 = base + (top - base) * i / steps
            p.append(part(ring([(a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny), (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)]),
                          0 if i == 0 else z0, base + (top - base) * (i + 1) / steps))
    gable(-17.0, -7.6, -11.7, 7.2, 9, 21.5)
    gable(45.4, -30.8, 51.3, -15.6, 9, 21)
    # The corner buttress with its pinnacle.
    b = ring([(-18.2, -9.2), (-16.0, -10.0), (-15.2, -7.8), (-17.4, -7.0)])
    p.append(part(b, 0, 14))
    p.append(part(ring([(-17.6, -8.8), (-16.2, -9.3), (-15.7, -8.0), (-17.1, -7.5)]), 14, 19, 2.5, 'pyramidal'))
    o1 = ring([(4.0, 1.5), (11.5, 27.1), (12.9, 32.0), (-1.1, 38.8), (-15.9, -6.6), (-17.8, -7.2), (-17.3, -8.4), (-15.3, -7.9),
               (19.8, -27.6), (28.2, -32.5), (30.8, -25.8), (45.1, -30.8), (46.3, -32.0), (51.6, -15.5), (42.0, -12.3),
               (55.2, 22.0), (41.9, 27.9), (39.4, 21.5), (38.6, 21.8), (27.0, -6.8)])
    # The south front: the stepped gable at the left, the long roof, the taller entrance wing at the right.
    mark = ['.#.........',
            '.#......##.',
            '##.....####',
            '###########',
            '###########',
            '#.#.#.##.##',
            '###########',
            '#.#.#.##.##',
            '#.#.#.##.##']
    return {'o': [o1], 'p': p, 'v': 40, 'g': mark}
