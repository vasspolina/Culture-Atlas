"""Casa da Musica, Avenida da Boavista, Porto (OMA, Rem Koolhaas and Ellen van Loon, 1999 to 2005).

A white concrete polyhedron standing alone on a travertine plaza: a block about 40 m high whose lower corners are sliced
away by big tilted facets, with the Sala Suggia running through it east to west and glazed at both ends. From the
photographs on Wikimedia Commons: the south face from Avenida da Boavista ("Casa da Musica - Porto, Portugal, 2012 -
002.jpg", the night view "Casa-da-musica(exterior).1000.jpg", "Exterior of Casa da Musica 01.jpg"), the south-east corner
("... 2012 - 003.jpg"), the north face ("Casa da Musica (53938659992).jpg", "(53939563321).jpg"), the west end and the
view across the field to the north-east, the aerial view from the south ("Casa da musica.jpg"), and Esri satellite
imagery. Published: the height, about 40 m at the top (OpenStreetMap also gives 40); nine storeys. Estimated from the
photographs: the facets (the south face's lower west part cut away up to about 25 m, its south-east corner up to
about 17 m, the north face's lower east part up to about 26 m, a small cut under the north-west corner), the
roof's gentle fall from 40 m to about 36 m along the north side, and the entrance stair on the south. The outline at roof
level is OpenStreetMap's (way 603359226), which fits the roof in the satellite image; it is also `o`, since the
overhangs cover that ground. The body is built as horizontal slices of the outline cut by the facet planes.
`along` runs east, `out` runs south, in metres from the pin, which lies on the roof near its middle.
"""

OUTLINE = [[-8.6312546, 41.1587321], [-8.6311204, 41.1590229], [-8.6310026, 41.1591283], [-8.6309530, 41.1591767],
           [-8.6304860, 41.1590831], [-8.6302988, 41.1587821], [-8.6304907, 41.1585982], [-8.6306296, 41.1585771],
           [-8.6308653, 41.1586012], [-8.6311470, 41.1586300], [-8.6312546, 41.1587321]]


def plane(p, q, r, inside=(0.0, 0.0, 20.0)):
    """The half-space on the inside of the plane through three points (east, north, z): (a, b, c, d) with
    a*e + b*n + c*z <= d inside."""
    u = [q[i] - p[i] for i in range(3)]
    v = [r[i] - p[i] for i in range(3)]
    a, b, c = u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]
    d = a * p[0] + b * p[1] + c * p[2]
    if a * inside[0] + b * inside[1] + c * inside[2] > d:
        a, b, c, d = -a, -b, -c, -d
    return a, b, c, d


def clip(poly, a, b, d):
    """The part of a polygon (east, north) where a*e + b*n <= d."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = a * p[0] + b * p[1] - d, a * q[0] + b * q[1] - d
        if fp <= 0:
            out.append(p)
        if (fp < 0) != (fq < 0) and fp != fq:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def draw(h):
    s = h.site(90)                                   # along = east, out = south
    roof = [s.of(p) for p in OUTLINE[:-1]]
    roof = [(a, -o) for a, o in roof]                # as (east, north)
    # The facets, each a plane through three points (east, north, height):
    cuts = [
        # South face, its lower west part: from the south-west corner at 25 m down to the ground by the stair.
        plane((-31.6, -30.1, 25.0), (-10.0, -33.0, 0.0), (-27.0, -10.0, 0.0)),
        # The south-east corner: from about 17 m at the corner down to the ground two-thirds along the south face,
        # the east side's ground floor glazed and set back under it.
        plane((23.4, -33.6, 17.5), (8.0, -35.6, 0.0), (39.5, -13.1, 15.5)),
        # North face, its lower east part: from the north-east corner at 26 m down to the ground halfway along.
        plane((23.8, 20.4, 26.0), (5.5, 25.2, 0.0), (28.0, -2.0, 0.0)),
        # A small cut under the north-west corner.
        plane((-15.3, 30.8, 7.0), (-6.0, 28.5, 0.0), (-24.0, 21.0, 0.0)),
    ]
    # The roof: flat at 40 m to a ridge across the building, falling gently from it to about 36 m on the north side.
    top = plane((-31.0, 2.0, 40.0), (37.0, -8.0, 40.0), (23.8, 20.4, 36.0))

    def section(z):
        poly = roof
        for a, b, c, d in cuts + [top]:
            poly = clip(poly, a, b, d - c * z)
        return poly

    p = []

    def slab(z0, z1, zs=None):
        poly = section((z0 + z1) / 2 if zs is None else zs)
        if len(poly) >= 3:
            p.append(h.part(s.ring([(e, -n) for e, n in poly]), z0, z1))
    # Below 26 m the facets narrow the building toward the ground: slices 2 m deep, each cut at its middle.
    z = 0.0
    while z < 26.0:
        slab(z, z + 2.0)
        z += 2.0
    # The body, whole, from 26 m to where the roof begins to fall (36 m at the north-east corner).
    slab(26.0, 36.0, 35.99)
    # The roof's fall: two slices up to 40 m, each the section at its own top (where the sloped roof still covers it).
    for z0, z1 in ((36.0, 38.0), (38.0, 40.0)):
        slab(z0, z1, z1 - 0.01)
    # The entrance stair on the south, rising from the plaza under the building.
    p.append(h.part(s.box(-7.0, 1.0, 39.5, 44.5), 0, 2.0))
    p.append(h.part(s.box(-7.0, 1.0, 34.5, 39.5), 0, 4.5))
    # Its mark: the south face with its window, the cuts below it to the narrow base, the glazed east end at the right.
    mark = ['###########',
            '#####..##.#',
            '#####..##.#',
            '#########.#',
            '.##########',
            '..#########',
            '...#######.',
            '....#####..',
            '.....###...']
    # Seen from Avenida da Boavista, south-south-east of it, as in the photographs.
    return {'o': [OUTLINE], 'p': p, 'v': 345, 'g': mark}
