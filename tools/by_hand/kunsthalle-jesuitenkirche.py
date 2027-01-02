"""Kunsthalle Jesuitenkirche, Pfaffengasse 26, Aschaffenburg: the former Jesuit church that the city runs as an art hall,
a tall nave between two lower aisles, a round apse towards the river and a ridge turret.

Sources: Bavaria's LoD2 building model (DEBY_LOD2_174386) for walls and ridge turret; the state's 20 cm surface model for
every other height; OpenStreetMap way 351908409 (name and number), which agrees; photographs in the record's folder
(sources.txt) of the long side, the apse end and the street front.

Measured, metres above the pavement at the street front (133.1 m above sea): nave ridge 26.2, nave eaves 19.2, aisles 13.2
at the outer wall and 14.5 at the nave, apse eaves 9.9, its lantern 18.0. The ground falls about 1.9 m to the apse, so that
end stands taller on its street. The ridge turret's stages and its top, 35.0, are read from a photograph of the long side
against the 29.2 m of the nave (the LoD2 model puts the top at 33.8; the surface model misses the thin spire). Estimated:
the three steps at the door.

Left out: the Jesuit college joined to the apse end on the north-east side (number 24, the Christian Schad Museum),
the gallery's balustrade, buttress caps, scrolls, niches and the door surround.

`along` runs south-west (bearing 223) from the apse to the street front; `out` runs north-west, to the open square.
"""
import math


def plane(h, s, pts, f):
    """A roof plane over a piece of ground, walls down to the ground: height = f[0] * along + f[1] * out + f[2]."""
    z = [f[0] * a + f[1] * o + f[2] for a, o in pts]
    q = h.part(s.ring(pts), 0, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
    east, north = -f[0] * s.u[0] - f[1] * s.v[0], -f[0] * s.u[1] - f[1] * s.v[1]
    q[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)      # the bearing it falls towards
    return q


def sector(s, a, o, r0, r1, d0, d1):
    return [(a + r * math.cos(math.radians(d)), o + r * math.sin(math.radians(d))) for r, d in ((r0, d0), (r0, d1), (r1, d1), (r1, d0))]


def draw(h):
    s = h.site(223, 49.975405, 9.143868)
    a0, a1, n0, n1, mid = -13.9, 15.3, -4.3, 7.2, 1.4      # nave: apse end, street front, two long walls, ridge
    e0, e1, eave, ridge = -9.4, 11.6, 19.2, 26.2           # where the ridge ends
    top0, top1 = (e0, mid), (e1, mid)

    def rise(p, q):                                        # the plane that climbs from the wall at p to the ridge at q
        return (ridge - eave) / (q - p)
    k0, k1, kn, ks = rise(a0, e0), rise(a1, e1), rise(n0, mid), rise(n1, mid)
    parts = [
        plane(h, s, [(a0, n0), (a1, n0), top1, top0], (0, kn, eave - kn * n0)),
        plane(h, s, [(a0, n1), (a1, n1), top1, top0], (0, ks, eave - ks * n1)),
        plane(h, s, [(a0, n0), (a0, n1), top0], (k0, 0, eave - k0 * a0)),
        plane(h, s, [(a1, n0), (a1, n1), top1], (k1, 0, eave - k1 * a1)),
        plane(h, s, [(a0, -6.9), (15.1, -6.9), (15.1, n0), (a0, n0)], (0, .5, 16.65)),
        plane(h, s, [(a0, 9.4), (15.2, 9.1), (15.2, n1), (a0, n1)], (0, -.62, 18.96)),
    ]
    for i in range(10):                                    # the apse: its lower roof, then the upper one up to the lantern
        d = 90 + 18 * i
        x = math.radians(d + 9)
        for r0, r1, z0, z1 in ((5.3, 4.3, 9.9, 11.2), (4.3, 1.2, 11.2, 13.6)):
            c0 = r0 * math.cos(math.radians(9))
            k = (z1 - z0) / ((r1 - r0) * math.cos(math.radians(9)))
            f = (k * math.cos(x), k * math.sin(x))
            parts.append(plane(h, s, sector(s, a0, mid, r0, r1, d, d + 18), (*f, z0 - k * c0 - f[0] * a0 - f[1] * mid)))
    parts += [
        h.part(s.circle(a0 - .1, mid, 1.3, 8), 11, 18.0, 1.4, 'dome'),
        h.part(s.circle(-4.8, mid, 1.15, 8), 24, 26.8),            # the ridge turret, from its foot up
        h.part(s.circle(-4.8, mid, .9, 8), 26.8, 28.3),
        h.part(s.circle(-4.8, mid, 1.25, 8), 28.2, 29.8, 1.4, 'dome'),
        h.part(s.circle(-4.8, mid, .45, 8), 29.6, 31.0),
        h.part(s.circle(-4.8, mid, .75, 8), 30.9, 31.2),
        h.part(s.circle(-4.8, mid, .5, 8), 31.2, 35.0, 3.8, 'cone'),
        h.part(s.box(a1, 17.4, mid - 2.9, mid + 2.9), 0, .3),
        h.part(s.box(a1, 16.9, mid - 2.4, mid + 2.4), 0, .6),
        h.part(s.box(a1, 16.4, mid - 1.9, mid + 1.9), 0, .9),
    ]
    apse = [(a0 + 5.3 * math.cos(math.radians(d)), mid + 5.3 * math.sin(math.radians(d))) for d in range(90, 271, 18)]
    outline = [(a0, 9.4), *apse, (a0, -6.9), (15.1, -6.9), (15.2, 9.1)]
    return {'o': [s.ring(outline)], 'p': parts, 'v': 110,
            'g': ['...#.......', '...#.......', '..###......', '..#######..', '.#########.', '.#########.', '.#.#.#.#.#.', '###########', '##.##.##.##', '##.##.##.##', '###########']}
