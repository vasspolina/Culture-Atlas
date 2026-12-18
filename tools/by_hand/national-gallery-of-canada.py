"""National Gallery of Canada, Ottawa (Moshe Safdie with Parkin Partnership, 1983 to 1988; opened May 1988).

OpenStreetMap maps the gallery in useful detail (outline way 39036376 and its building parts), but the Great Hall is
cut into some ninety small facets. Here the outline and the main parts are kept as mapped, rounded to half a metre, and
the Great Hall is redrawn as its three glass tiers. Sources: the OpenStreetMap parts, satellite imagery (Esri World
Imagery), and two Wikimedia Commons photographs (from the south, across the river cliff; and from Major's Hill Park).

Published or mapped: the Great Hall's top at 42.7 m (OpenStreetMap; about 43 m in a published fact sheet), the
tier heights 21, 31.5 and 42 m and their plans, the colonnade at 20 m, the gallery block at 18 and 21 m, the entrance
pavilion at 11 and 21 m. Estimated from the photograph from the south: the eaves of the tiers (18, 27 and 36 m), the
small lantern on the entrance pavilion (23 m), and the long south-west wall at 16 m (mapped as 11 m, but it rises
nearly to the colonnade's height in the photograph). The Curatorial Wing to the north-west is a separate building and is
left out.

`along` runs north-east (bearing 58), with the colonnade from the Great Hall to the entrance pavilion on Sussex Drive;
`out` runs south-south-east, toward Major's Hill Park and St Patrick Street. The origin is the pin; the Great Hall
stands at along -34, out 41.5.
"""

OUTLINE = [(86.0, 53.5), (89.5, 50.0), (92.5, 50.0), (92.0, 47.5), (95.5, 44.5), (95.5, 40.5), (92.0, 37.0),
           (92.0, 34.5), (89.5, 34.5), (86.5, 31.0), (87.0, -10.5), (90.0, -14.0), (90.0, -17.0), (87.0, -21.0),
           (87.0, -24.0), (83.0, -24.5), (83.0, -21.0), (79.5, -17.5), (73.0, -18.0), (72.5, -14.0), (75.0, -13.5),
           (75.0, -11.0), (22.0, -11.0), (22.5, -31.0), (25.0, -33.5), (25.0, -39.5), (22.5, -42.0), (23.0, -55.5),
           (27.0, -55.5), (27.0, -64.0), (22.5, -64.0), (-38.0, -64.5), (-61.0, -42.0), (-66.5, -42.0),
           (-66.5, -46.0), (-69.5, -46.0), (-77.5, -38.5), (-77.5, -36.0), (-70.5, -28.0), (-70.5, 22.0),
           (-65.5, 27.0), (-63.0, 27.0), (-63.0, 30.0), (-59.5, 33.5), (-57.0, 33.5), (-56.5, 37.0), (-55.0, 38.5),
           (-51.5, 38.5), (-51.5, 44.0), (-48.5, 47.5), (-48.5, 50.0), (-46.0, 50.0), (-42.5, 53.0), (-42.5, 56.0),
           (-40.0, 56.0), (-37.0, 59.0), (-31.5, 59.0), (-28.5, 56.0), (-25.5, 56.0), (-25.5, 53.0), (-22.5, 50.0),
           (-19.5, 50.5), (-19.5, 47.5), (-16.5, 44.5), (-16.5, 43.5), (-14.0, 43.5), (71.0, 45.5), (71.0, 44.0),
           (72.5, 44.0), (76.0, 47.5), (76.0, 50.5), (79.0, 50.0), (82.5, 53.5)]

# The gallery block at 18 m, wrapped round the Great Hall and the central galleries.
BLOCK = [(-14.0, 43.5), (-14.0, 38.5), (71.0, 39.0), (71.0, 37.0), (-14.0, 36.5), (-14.0, 21.5), (-28.5, 21.5),
         (-28.0, -11.5), (22.0, -11.0), (22.5, -64.0), (-38.0, -64.5), (-61.0, -42.0), (-61.0, -32.0),
         (-53.5, -24.5), (-54.5, 26.5), (-51.5, 27.0), (-51.5, 30.5), (-48.5, 33.5), (-48.5, 35.5), (-46.0, 35.5),
         (-46.0, 33.0), (-42.5, 29.5), (-40.0, 30.0), (-40.0, 27.5), (-37.0, 24.5), (-31.0, 24.5), (-28.0, 27.5),
         (-28.0, 30.0), (-25.0, 30.0), (-22.0, 33.0), (-22.0, 36.0), (-19.5, 36.0), (-16.5, 39.0), (-16.5, 43.5)]
# The central galleries at 21 m, between the colonnade and the north side.
CENTRE = [(-14.0, 21.5), (-14.0, 36.5), (79.0, 37.0), (79.0, 33.5), (79.5, -11.0), (-28.0, -11.5), (-28.5, 21.5)]
# The entrance pavilion's base, 11 m, on Sussex Drive.
ENTRY = [(76.0, 47.5), (78.5, 47.5), (79.0, 50.0), (82.5, 53.5), (86.0, 53.5), (89.5, 50.0), (89.5, 48.0),
         (92.0, 47.5), (95.5, 44.5), (95.5, 40.5), (92.0, 37.0), (89.5, 37.0), (89.5, 34.5), (86.5, 31.0),
         (82.5, 31.0), (79.0, 33.5), (79.0, 37.0), (75.5, 37.0), (72.5, 40.0), (72.5, 44.0)]
# The south-west wing along the lawn toward Nepean Point.
WEST = [(-48.5, 35.5), (-51.5, 38.5), (-55.0, 38.5), (-56.5, 37.0), (-57.0, 33.5), (-59.5, 33.5), (-63.0, 30.0),
        (-63.0, 27.0), (-65.5, 27.0), (-70.5, 22.0), (-70.5, 15.5), (-68.0, 15.5), (-67.5, -32.5), (-64.0, -35.5),
        (-64.0, -38.5), (-66.5, -41.5), (-66.5, -42.0), (-61.0, -42.0), (-61.0, -32.0), (-53.5, -24.5),
        (-54.5, 26.5), (-51.5, 27.0), (-51.5, 30.5), (-48.5, 33.5)]
TERRACE = [(-70.5, 15.5), (-70.5, -28.0), (-77.5, -36.0), (-77.5, -38.5), (-69.5, -46.0), (-66.5, -46.0),
           (-66.5, -42.0), (-70.0, -41.5), (-72.5, -38.5), (-72.5, -35.5), (-70.0, -33.0), (-67.5, -32.5),
           (-68.0, 15.5)]
NORTHEAST = [(83.0, -10.5), (87.0, -10.5), (86.5, 31.0), (82.5, 31.0), (79.0, 33.5), (79.5, -14.0), (79.5, -17.5),
             (73.0, -18.0), (72.5, -14.0), (75.0, -13.5), (75.0, -11.0)]


def draw(h):
    s = h.site(58)
    part = h.part
    p = []
    p.append(part(s.ring(BLOCK), 0, 18.0))
    p.append(part(s.ring(CENTRE), 0, 21.0))
    p.append(part(s.ring(WEST), 0, 16.0))
    p.append(part(s.ring(TERRACE), 0, 3.2))
    p.append(part(s.ring(NORTHEAST), 0, 3.2))
    # The colonnade: the glazed ramp hall along the south front, under a low glass gable.
    p.append(part(s.box(-14, 71, 39, 45), 0, 20.0, 2.0, 'gabled'))
    # The two glass roofs over the courts of the central galleries: a hipped one and a low rounded one.
    p.append(part(s.box(-13.5, 13, 4, 22), 21.0, 27.0, 6.0, 'hipped'))
    p.append(part(s.box(46.5, 64.5, 4, 22), 21.0, 27.0, 6.0, 'dome'))
    # Glazed gables on the roof of the west and north galleries.
    p.append(part(s.box(-36.5, -30.5, -29, 21), 18.0, 20.0, 2.0, 'gabled'))
    p.append(part(s.box(-16, 19, -40, -33), 18.0, 22.0, 2.0, 'gabled'))
    p.append(part(s.box(19, 24, -42, -31), 18.0, 20.0))

    def octagon(a, o, half, flat):
        """An octagon with its long faces on the diagonals: points at `half` on the axes, square faces `flat` wide."""
        f = flat / 2
        return s.ring([(a + half, o - f), (a + half, o + f), (a + f, o + half), (a - f, o + half),
                       (a - half, o + f), (a - half, o - f), (a - f, o - half), (a + f, o - half)])
    # Glass turrets: one on the north-west galleries, the low one at the west corner, one at the north-east corner.
    p.append(part(octagon(-33, -37, 5, 4), 18.0, 28.0, 6.0, 'mansard'))
    p.append(part(octagon(-68.5, -37, 4.5, 4), 0, 13.0, 2.0, 'mansard'))
    p.append(part(octagon(84.5, -15.5, 5.5, 4), 0, 7.0, 3.0, 'mansard'))
    # The entrance pavilion: a granite base, a glass crown and a small lantern.
    p.append(part(s.ring(ENTRY), 0, 11.0))
    p.append(part(octagon(84.5, 42.5, 5.5, 4), 11.0, 21.0, 3.0, 'mansard'))
    p.append(part(s.box(83, 86, 41, 44), 21.0, 23.0, 2.0, 'pyramidal'))
    for a0, a1, o0, o1 in ((90, 92, 34.5, 37), (89.5, 92, 48, 50), (76.5, 79, 47.5, 50), (71, 74, 37, 44)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 8.0))
    # The Great Hall: three glass tiers, each with sloping glass up to the next, and a small cap.
    a, o = -34.0, 41.5
    p.append(part(octagon(a, o, 17.5, 5.5), 0, 21.0, 3.0, 'mansard'))
    p.append(part(octagon(a, o, 11.8, 5.4), 21.0, 31.5, 4.5, 'mansard'))
    p.append(part(octagon(a, o, 6.0, 5.2), 31.5, 42.0, 6.0, 'mansard'))
    p.append(part(s.box(a - 2.7, a + 2.7, o - 2.6, o + 2.6), 42.0, 42.7, 0.7, 'pyramidal'))
    # Its mark: the Great Hall's three tiers, and the colonnade running off to the right.
    mark = ['...#.......',
            '..###......',
            '..###......',
            '.#####.....',
            '.#####.....',
            '#######....',
            '#######....',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '###########']
    # Seen from the south, from Major's Hill and the river cliff: the colonnade face on, the Great Hall to its left.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 330, 'g': mark}
