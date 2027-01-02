"""DA, Kunsthaus Kloster Gravenhorst, Klosterstrasse 10, Hoerstel: the former Cistercian convent that Steinfurt district
runs as an art centre, two long ranges under steep tiled roofs at a right angle, and the detached bake and brew house.

Sources: North Rhine-Westphalia's LoD2 building model (DENW53AL0000pgp0 and pgp2) for the walls, which OpenStreetMap ways
304703170 and 306215297 match; the state's 0.5 m surface model for every roof plane; photographs in the record's folder
(sources.txt) from the south-west, the south, the court and the mill pond to the east. agn (architects of the conversion)
names the convent, the mill and the bake and brew house as one project; the convent and the brew house share number 10.

Measured, metres above the pavement at the south front (50.75 m above sea): south range ridge 15.6, eaves 9.4 and 9.7;
west range ridge 14.2, eaves 7.5 outside and 9.9 on the court. The south roof runs on over the end of the west range and is
cut by its end wall at 12.3, which gives that wall its clipped gable. Brew house ridge 14.1, eaves 7.4 above its own ground,
which lies 0.6 m higher. Stepped east gable: top 15.8 from the surface model, the two lower steps read from a photograph.

Left out: the church of St. Bernhard with the spire, which closes the court on the north side (a parish church with its own
number, 8), the mill, the chimney on the gable, the plant box on the roof, the entrance stairs, bridges and walls.

`along` runs east (bearing 95.5) along the south range; `out` runs south, towards the moat bridge.
"""
import math


def plane(h, s, pts, f):
    """A roof plane over a piece of ground, walls down to the ground: height = f[0] * along + f[1] * out + f[2]."""
    z = [f[0] * a + f[1] * o + f[2] for a, o in pts]
    q = h.part(s.ring(pts), 0, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
    east, north = -f[0] * s.u[0] - f[1] * s.v[0], -f[0] * s.u[1] - f[1] * s.v[1]
    q[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)      # the bearing it falls towards
    return q


def draw(h):
    s = h.site(95.5, 52.2872, 7.62417)
    SOUTH, NORTH = (0, -1.154, 45.315), (0, 1.125, -13.312)            # south range: towards the moat, towards the court
    WEST, COURT = (.906, .031, 34.11), (-.786, -.031, -3.154)          # west range: outside, towards the court
    end, mid, top, bend = (-21.3, 25.72), (-22.86, 24.42), (-21.37, -17.45), (-17.3, 20.15)
    parts = [
        plane(h, s, [(-18.8, 25.72), (43.9, 25.72), (44.6, 30.8), (-18.8, 30.8)], SOUTH),
        plane(h, s, [end, (-18.8, 25.72), (-18.8, 28.6), (-25.05, 28.6)], SOUTH),
        plane(h, s, [end, (43.9, 25.72), (43.1, 20.15), bend, mid], NORTH),
        plane(h, s, [(-30.4, 28.6), (-25.05, 28.6), mid, top, (-28.8, -17.7)], WEST),
        plane(h, s, [(-25.05, 28.6), end, mid], WEST),
        plane(h, s, [mid, bend, (-16, -17.2), top], COURT),
    ]
    gable = s.front((43.1, 20.15), (44.6, 30.8), (0, 25))              # the stepped gable, metres from its court corner
    for half, z in ((gable.long / 2, 10.9), (3.95, 13.1), (2.15, 15.8)):
        parts.append(h.part(gable(gable.long / 2 - half, gable.long / 2 + half, -.5, .15), 0, z))

    def brew(w, l):                                                    # the brew house: metres across, metres south
        return (41.6 + .955 * w + .2955 * l, 42 - .297 * w + .9553 * l)
    W, L = 9.43, 14.55
    for side in (0, W):
        edge = [brew(side, 0), brew(side, L)], [brew(W / 2, 0), brew(W / 2, L)]
        q = s.slope(edge[0], edge[1], 7.4, 14.1)
        q[1] = 0                                                       # walls down to the ground
        parts.append(q)
    outline = [(-28.8, -17.7), (-16, -17.2), bend, (43.1, 20.15), (44.6, 30.8), (-18.8, 30.8), (-18.8, 28.6), (-30.4, 28.6), (-30.1, 20.1)]
    return {'o': [s.ring(outline), s.ring([brew(0, 0), brew(W, 0), brew(W, L), brew(0, L)])], 'p': parts, 'v': 40,
            'g': ['..#........', '.#########.', '###########', '###########', '#.#.#.#.#.#', '###########', '#.#.###.#.#', '###########']}
