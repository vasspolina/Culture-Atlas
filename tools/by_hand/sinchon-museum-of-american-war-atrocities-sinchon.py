"""Sinchon Museum of American War Atrocities, Sinchon, South Hwanghae: the building of 2015 (architect not published).

The museum was rebuilt on a new site between February and July 2015. The new building is a fan in plan: a long
front curved inwards around a forecourt with two grave mounds, a taller block in the middle with four tall piers
and a flat roof that sails out over them, a wing each side with seven piers before a mosaic wall under its own
overhanging roof, a raised roof box near the end of each wing, a low porch at each end, and a lower block behind
the middle. The middle stands on a terrace above a dark retaining wall.

Sources. The plan is measured from Esri World Imagery (zoom 18) laid over OpenStreetMap: the tombs, paths and
houses around it agree with the map to a few metres, so positions are taken from the picture. OpenStreetMap's own
outline of the building (way 443999162, "신천박물관", surveyed 2016) has the same fan shape and the same arc centre,
but is some 33 m deep and lies about 10 m too far west beside the roofs in the picture; it is not used. The front
was seen in three photographs: a Korean Central Television frame of the entrance with a queue (NK News / Korea
Risk, February 2020), a Koryo Tours photograph from the forecourt steps (2017) and a frontal view over the two
mounds from a blog. No dimension of the building is published. Every height is an estimate from the people
standing below the terrace in the television frame: the wings about 14.5 m and the middle about 19.5 m above the
terrace, the terrace about 3 m above the forecourt. The back was seen only from above.

The frame is set at the centre of the arc, in the forecourt, 38.353376, 125.496852. The building's axis runs from
there on bearing 288.5; `along` runs with the front, from its south end to its north end (bearing 18.5); `out`
runs from the building towards the forecourt, so the building lies at out < 0. Parts are given as (radius from the
arc's centre, degrees off the axis: positive to the north). The record's pin is the middle of the museum grounds,
in the trees about 95 m east-south-east of the front; the building's middle is near 38.35369, 125.49566.
"""


def draw(h):
    s = h.site(18.5, 38.353376, 125.496852)
    part = h.part

    def arc(r0, r1, d0, d1, n=0):
        # A piece of the fan between two radii and two angles off the axis.
        return s.arc(0, 0, r0, r1, 270 + d0, 270 + d1, n or max(2, int(abs(d1 - d0) / 2.5)))

    def pier(r, d, size=1.3):
        w = size / r * 57.3 / 2
        return arc(r - size / 2, r + size / 2, d - w, d + w, 1)

    T = 3.0                       # the terrace the building stands on, above the forecourt
    WING, MID = T + 14.5, T + 19.5
    SLAB = 3.0                    # the depth of the roof and its entablature
    C, E = 13.5, 32.5             # half the middle block, and the end of each wing, in degrees
    p = []
    # The terrace before the middle, on its dark retaining wall, and the plinth under the whole building.
    p.append(part(arc(74, 97, -14, 14), 0, T))
    p.append(part(arc(96, 127, -E, E), 0, T))
    for sign in (-1, 1):
        d0, d1 = sorted((sign * C, sign * E))
        # The wing: the mosaic wall, seven piers before it, and the roof sailing over them.
        p.append(part(arc(101, 126, d0, d1), T, WING - SLAB))
        for i in range(7):
            p.append(part(pier(98.5, sign * (C + (E - C - 1.0) * (i + 0.6) / 7)), T, WING - SLAB))
        p.append(part(arc(96, 127, d0, d1), WING - SLAB, WING))
        # The raised box on the roof near the wing's end.
        e0, e1 = sorted((sign * 24.5, sign * 32))
        p.append(part(arc(106, 121, e0, e1), WING, WING + 2.5))
        # The low porch at the end.
        f0, f1 = sorted((sign * E, sign * (E + 2.5)))
        p.append(part(arc(103, 122, f0, f1), T, WING - 5.0))
        p.append(part(arc(100, 124, f0, f1), WING - 5.0, WING - 3.5))
    # The middle block: walls, four tall piers in two pairs, and the roof that sails out over them.
    p.append(part(arc(98, 129, -C, C), T, MID - SLAB))
    for d in (-12.0, -9.0, 9.0, 12.0):
        p.append(part(pier(95.5, d, 1.5), T, MID - SLAB))
    p.append(part(arc(93, 130, -C - 0.5, C + 0.5), MID - SLAB, MID))
    # The canopy over the doors, on two posts.
    for d in (-3.0, 3.0):
        p.append(part(pier(92.5, d, 0.9), T, T + 5.5))
    p.append(part(arc(91, 98, -3.6, 3.6), T + 5.5, T + 6.6))
    # The lower block behind the middle (it sits a little north of the axis).
    p.append(part(arc(129, 143, -5.5, 9.5), 0, T + 12.0))

    # The ground it covers: the terrace, the two wings with their porches, the middle and the block behind.
    def pol(r, d):
        import math
        t = math.radians(d)
        return (r * math.sin(t), -r * math.cos(t))

    def run(r, d0, d1):
        n = max(1, int(abs(d1 - d0) / 2.5))
        return [pol(r, d0 + (d1 - d0) * i / n) for i in range(n + 1)]

    o = s.ring(run(100, -E - 2.5, -E) + run(96, -E, -14) + run(74, -14, 14) + run(96, 14, E) + run(100, E, E + 2.5)
               + run(124, E + 2.5, E) + run(127, E, C + 0.5) + run(130, C + 0.5, 9.5) + run(143, 9.5, -5.5)
               + run(130, -5.5, -C - 0.5) + run(127, -C - 0.5, -E) + run(124, -E, -E - 2.5))
    # Its mark: the tall middle under its wide roof, the piers of the two wings.
    mark = ['..#######..',
            '...#.#.#...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '###########']
    # Seen from the forecourt: the front faces east-south-east, so the camera looks west-north-west.
    return {'o': [o], 'p': p, 'v': 288, 'g': mark}
