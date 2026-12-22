"""Fundación Casa de los Tres Mundos, in the Casa de los Leones, Plaza de la Independencia, Granada, Nicaragua.

A colonial courtyard house on the east side of the Plaza de la Independencia (the plaza's northern half, north of the
cathedral). The stone portal of the lions is the oldest piece. The house was burnt in 1856 and rebuilt, and an owner
raised it to two storeys between 1920 and 1926 (Granada historical marker, quoted by hmdb.org and vianica.com). The
foundation of Ernesto Cardenal and Dietmar Schönherr bought it in 1987 (sources differ: 1986 to 1992) and restored it as an arts centre
with workshops, a library, an auditorium and gardens round its courtyards. The state seized it in August 2024.

Sources: OpenStreetMap way 266237083 "Casa de los Tres Mundos" (amenity arts_centre, Calle El Arsenal; about 3600 m²,
no heights, KG ground survey 2016), whose outline is kept as `o` and gives every corner below. Photographs seen: the
nicapod blog (April 2008) "Tres Mundos entry", the stone portal set in a two-storey gallery of white columns with a
balustrade above and a timber eave over it, and its photograph of the clay-tiled roofs. No aerial view or frontal
photograph of the whole facade was seen.
Published: two storeys (marker). Estimated: everything else. The storeys are taken as 4.5 m each with a 2.5 m tiled
roof (ridge 11.5 m), the back ranges as one storey of 4.5 m with a 2 m tiled roof, as Granada's houses are; the
courtyard layout (a two-storey front court behind the plaza range, a lower garden court behind it, a back range and
a north wing round a small court) is assumed from the footprint, not seen.

Frame: h.site(0) at the outline's middle, 11.931327, -85.953106: `along` runs north, `out` runs east, in metres. The
plaza front is the west side (out about -40); the main block narrows from 32 m deep there to 23 m at its east end, so
its ranges are laid in its four corners by proportion (u west to east, w south to north) rather than as boxes.
"""

LAT, LON = 11.931327, -85.953106

# Corners of the main block and the north wing, as (along, out), from way 266237083.
MAIN = {'sw': (-27.6, -39.2), 'se': (-20.1, 62.1), 'ne': (2.5, 62.1), 'nw': (4.9, -40.3)}
WING = {'sw': (2.2, 26.4), 'se': (2.5, 61.5), 'ne': (30.2, 59.7), 'nw': (27.2, 25.2)}


def draw(h):
    s = h.site(0, LAT, LON)

    def pt(q, u, w):
        """A point of quad q: u from its west side (0) to its east side (1), w from south (0) to north (1)."""
        south = [q['sw'][i] + (q['se'][i] - q['sw'][i]) * u for i in (0, 1)]
        north = [q['nw'][i] + (q['ne'][i] - q['nw'][i]) * u for i in (0, 1)]
        return (south[0] + (north[0] - south[0]) * w, south[1] + (north[1] - south[1]) * w)

    def zone(q, u0, u1, w0, w1):
        return s.ring([pt(q, u0, w0), pt(q, u1, w0), pt(q, u1, w1), pt(q, u0, w1)])

    p = []

    def two(q, u0, u1, w0, w1, shape='hipped'):
        p.append(h.part(zone(q, u0, u1, w0, w1), 0, 11.5, 2.5, shape))

    def one(q, u0, u1, w0, w1, shape='hipped'):
        p.append(h.part(zone(q, u0, u1, w0, w1), 0, 6.5, 2.0, shape))

    # The plaza range: two storeys, 12 m deep, its gallery of columns facing the plaza under the same roof.
    two(MAIN, 0.0, 0.12, 0.0, 1.0)
    # The front court's side ranges, two storeys, and the range across its back.
    two(MAIN, 0.12, 0.36, 0.0, 0.25, 'gabled')
    two(MAIN, 0.12, 0.36, 0.78, 1.0, 'gabled')
    two(MAIN, 0.36, 0.43, 0.0, 1.0, 'gabled')
    # The garden court's side ranges, one storey.
    one(MAIN, 0.43, 0.78, 0.0, 0.24, 'gabled')
    one(MAIN, 0.43, 0.78, 0.80, 1.0, 'gabled')
    # The back range along the east side.
    one(MAIN, 0.78, 1.0, 0.0, 1.0)
    # The north wing reaching up to Calle El Arsenal: four one-storey ranges round a small court.
    one(WING, 0.0, 1.0, 0.0, 0.25, 'gabled')
    one(WING, 0.0, 1.0, 0.75, 1.0, 'gabled')
    one(WING, 0.0, 0.22, 0.25, 0.75, 'gabled')
    one(WING, 0.78, 1.0, 0.25, 0.75, 'gabled')

    o = [[[x[0], x[1]] for x in s.ring([
        (4.1, -6.6), (1.4, -6.5), (1.4, -4.1), (0.5, -2.8), (1.9, 26.4), (27.2, 25.2), (30.2, 59.7), (-10.7, 61.8),
        (-20.1, 62.1), (-24.8, -1.8), (-27.6, -39.2), (-6.2, -40.0), (4.9, -40.3), (4.9, -31.1), (5.1, -26.0),
        (3.8, -26.0), (4.1, -11.0)])]]

    # The plaza front: a tiled roof over two tiers of columns, the stone portal rising in the middle.
    mark = [
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.###.#.#',
        '#####.#####',
        '#.#.#.#.#.#',
        '#.##...##.#',
        '#.##...##.#',
        '###########',
    ]
    # The famous side faces west onto the plaza, so the camera looks east.
    return {'o': o, 'p': p, 'v': 90, 'g': mark}
