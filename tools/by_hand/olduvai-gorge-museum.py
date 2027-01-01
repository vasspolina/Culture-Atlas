"""Olduvai Gorge Museum, Ngorongoro Conservation Area: the new museum of 2017 on the rim of the gorge.

Five round pavilions of rough stone under twelve-sided conical roofs of dark tiles stand in a ring, joined by a lower
curved range with a pitched roof, round a circular court; a sixth, smaller round pavilion stands in the middle of the court.
The entrance, with the museum's name over the door, is in one of the five pavilions.

Sources: the five pavilions, the links and the court roof from OpenStreetMap (way 478260214, "The New Olduvai Gorge
Museum", and its parts); Esri's aerial view; two drone photographs of the ring from the south and ground photographs of
the entrance pavilion with "Olduvai Gorge Museum" over the door (safari operators' and travel pages).
Read from photographs: the stone walls about 3.1 m (a visitor at the door), the cones rising about 35 degrees to 8.2 m, the
link range's ridge about 5.2 m, the court pavilion 6.6 m. The width of the link range, 6 m, and the pavilions' size (walls 12 m across, roofs 15 m) are read from the aerial view
and the drone photographs (OpenStreetMap draws both smaller). Not drawn: the old museum building and the other round
buildings to the east and south, and the steps and porch posts of the entrance.

`along` runs east, `out` runs south; the origin is the pin, which stands about 30 m east of the ring's centre.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    cx, cy = -25.6, 19.3
    pav = [(-16.8, 6.5), (-33.4, 6.1), (-40.1, 24.4), (-26.3, 34.9), (-11.4, 25.3)]
    R, ROOF, WALL, APEX = 6.0, 7.6, 3.1, 8.2
    p = []
    # The link range: walls, then a pitched roof stepped to its ridge.
    for k in range(5):
        a0, a1 = 72 * k, 72 * (k + 1)
        p.append(part(s.arc(cx, cy, 10.5, 16.5, a0, a1, 12), 0, WALL))
        p.append(part(s.arc(cx, cy, 10.0, 17.0, a0, a1, 12), WALL, WALL + 0.8))
        p.append(part(s.arc(cx, cy, 11.2, 15.8, a0, a1, 12), WALL + 0.8, WALL + 1.6))
        p.append(part(s.arc(cx, cy, 12.4, 14.6, a0, a1, 12), WALL + 1.6, 5.2))
    for a, o in pav:
        p.append(part(s.circle(a, o, R, 12), 0, WALL))
        p.append(part(s.circle(a, o, ROOF, 12), WALL, APEX, APEX - WALL, 'cone'))
    # The pavilion in the court.
    p.append(part(s.circle(cx, cy, 5.0, 12), 0, 3.0))
    p.append(part(s.circle(cx, cy, 6.2, 12), 3.0, 6.6, 3.6, 'cone'))
    # The ground it covers: the ring and the five pavilions standing out of it.
    ring = []
    for d in range(0, 360, 5):
        t = math.radians(d)
        ux, uy = math.cos(t), math.sin(t)
        far = 16.5
        for a, o in pav:
            along, off = (a - cx) * ux + (o - cy) * uy, (a - cx) * uy - (o - cy) * ux
            if along > 0 and abs(off) < R:
                far = max(far, along + math.sqrt(R * R - off * off))
        ring.append((cx + ux * far, cy + uy * far))
    mark = ['.....#.....',
            '....###....',
            '.#.#####.#.',
            '###.###.###',
            '###.....###',
            '.#...#...#.',
            '....###....',
            '.#.#####.#.',
            '###.....###',
            '###########',
            '.#########.']
    return {'o': [s.ring(ring)], 'p': p, 'v': 10, 'g': mark}
