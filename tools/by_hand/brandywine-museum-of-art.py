"""Brandywine Museum of Art, 1 Hoffman's Mill Road, Chadds Ford (Hoffman's Mill, a brick grist mill of 1864, converted
by James R. Grieves Associates, opened 1971; enlarged by Grieves in 1984; mirrored-glass addition by GWWO Architects
in the 2000s).

Sources: Bing aerial imagery of the site, measured on a 5 m grid (the plan positions and sizes below come from it);
Wikimedia Commons photographs ("Brandywine River Museum - DSC01926.JPG" from the riverbank, "Mill at Brandywine
MoA.jpg" of the mill's gable end and glass lobby from the courtyard, "Brandywine river museum.JPG" of the mill's long
side, "Brandywine River Museum of Art along the river.jpg", "Brandywine Museum lobby.jpg" inside the first glass
tower); GWWO's project photographs of the courtyard and of the curved addition from the drive. OpenStreetMap's
outline matches the imagery at the mill but sits about 5 m west of it at the southern half, so it is not used.
No heights are published: all are estimates from the photographs (mill three storeys to the eaves plus a steep gable,
about 12 m and 17.5 m; the glass towers three glazed storeys on a concrete base, about 12 m; the 2000s addition a
recessed ground floor under two mirrored storeys, about 12-13.5 m).

The building runs along the west bank of the Brandywine Creek: from the mill at the north, past the first curved
glass tower and a long skylit gallery wing, to the second glass tower and the addition, whose mirrored quarter-drum
faces the entrance drive. `along` (frame s) runs down that line, bearing 148, from the north (the mill) to the south;
`out` runs to its right, towards the river. The mill is turned about 20 degrees from the rest and has its own frame m
(bearing 79, `along` east along its ridge, `out` south), set at its north-west corner.
"""
import math


def draw(h):
    part = h.part
    s = h.site(148)
    m = h.site(79, 39.870271, -75.593313)

    def pie(site, a, o, r, deg0, deg1, n=24):
        t = [math.radians(deg0 + (deg1 - deg0) * i / n) for i in range(n + 1)]
        return site.ring([(a, o)] + [(a + r * math.cos(x), o + r * math.sin(x)) for x in t])

    p = []
    # Hoffman's Mill: the main block, its ridge east-west, and the cross-gabled wing to the south (the gable seen
    # over the long side), both brick, three storeys and an attic.
    p.append(part(m.box(-1, 20.5, 0, 14), 0, 17.5, 5.5, 'gabled'))
    p.append(part(m.box(2.5, 13, 5, 17.5), 0, 17.0, 5.0, 'gabled'))
    # The first glass tower: a half-drum of glass on the wing's south face, with the white stair core rising out of
    # its roof inside a ring of skylight.
    p.append(part(pie(m, 7.8, 17.5, 10.0, -5, 185), 0, 12.0))
    p.append(part(m.circle(8.5, 19.0, 6.0, 24), 12.0, 12.6))
    p.append(part(m.circle(8.5, 19.0, 4.2, 24), 12.0, 14.0))
    # The 1971 lobby along the courtyard, between the mill's east gable and the gallery wing, under a slate roof.
    p.append(part(s.ring([(-23.5, -7.5), (-21.4, -10.4), (-10.6, -5.3), (-10.6, -1.0), (-16.0, -1.0)]), 0, 9.0))
    # The skylit gallery wing that runs south along the river.
    p.append(part(s.box(-10.6, 11.0, -5.2, 5.0), 0, 11.0))
    # The second glass tower: a half-drum to the river on a recessed ground floor.
    p.append(part(pie(s, 18.5, 5.7, 6.2, 0, 180), 0, 3.5))
    p.append(part(pie(s, 18.5, 5.7, 7.5, 0, 180), 3.5, 11.5))
    # The addition: a block of galleries on the line of the wing, and the mirrored quarter-drum to the east, its
    # ground floor set back behind columns and its roof rising inwards; the brick stair tower with a sloping roof.
    p.append(part(s.box(11.0, 37.0, -6.0, 5.7), 0, 12.5))
    p.append(part(pie(s, 37.0, -5.0, 19.8, 180, 270), 0, 4.0))
    p.append(part(pie(s, 37.0, -5.0, 22.0, 180, 270), 4.0, 12.0))
    p.append(part(pie(s, 37.0, -5.0, 14.0, 180, 270), 12.0, 13.5))
    p.append(part(s.box(11.0, 15.5, -10.5, -6.0), 0, 15.5, 2.0, 'skillion'))
    # The open shed with a shingled roof along the courtyard's east side.
    p.append(part(s.box(-26.0, 6.4, -20.3, -16.0), 0, 4.5, 1.6, 'gabled'))

    # The ground covered: the building from the mill round to the addition, and the shed.
    ring = [m.at(-1, 0), m.at(20.5, 0), m.at(20.5, 14)]
    ring += [s.at(-21.4, -10.4), s.at(-10.6, -5.3), s.at(11.0, -6.0), s.at(11.0, -10.5), s.at(15.5, -10.5)]
    ring += [s.at(37.0 + 22 * math.cos(math.radians(d)), -5.0 + 22 * math.sin(math.radians(d))) for d in range(195, 271, 15)]
    ring += [s.at(37.0, -5.0), s.at(37.0, 5.7)]
    ring += [s.at(18.5 + 7.5 * math.cos(math.radians(d)), 5.7 + 7.5 * math.sin(math.radians(d))) for d in range(0, 181, 20)]
    ring += [s.at(11.0, 5.0)]
    ring += [m.at(7.8 + 10 * math.cos(math.radians(d)), 17.5 + 10 * math.sin(math.radians(d))) for d in range(5, 186, 20)]
    ring += [m.at(-1, 14)]
    shed = s.box(-26.0, 6.4, -20.3, -16.0)
    # Its mark: the river front, the mill's gable at the left, then the glass towers and the long wing.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#.#.#.##...',
            '#########..',
            '#.#.######.',
            '#####.#####',
            '#####.#####',
            '###########']
    # Seen from the far bank of the creek, to the south-west: the mill, the glass towers and the gallery wing.
    return {'o': [ring + [ring[0]], shed], 'p': p, 'v': 45, 'g': mark}
