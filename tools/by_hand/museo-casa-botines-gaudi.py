"""Casa Botines (Casa Fernández y Andrés), Plaza de San Marcelo 5, León (Antoni Gaudí, 1891-92), now the Museo Casa Botines Gaudí.

From OpenStreetMap's footprint (way 45522253, "Casa Botines", Wikidata Q2547508) and the Spanish and English Wikipedia
articles. Published: a trapezoidal plan with facades of 35.5 m (north), 28.5 m (south), 25 m (east) and 20 m (west), which
the mapped outline matches within a metre; a half-basement, a 4.80 m ground floor, a 3.37 m main floor, three floors of
about 2.57 m, and an attic as tall as two floors under a steep slate roof; four cylindrical corner towers on corbels, each
under a conical slate spire. Estimated: the basement rising about 1.5 m above the moat, so the eaves at about 17.5 m; the
roof about 9 m tall (ridge near 26.5 m); the towers about 2.6 m in radius, starting on their corbels at about 6 m, with
spires rising to about 31 m. The six skylights, chimneys, moat and window crenellations are left out.
The frame is h.site(0) at the building's middle: `along` runs north, `out` runs east, in metres.
The main facade, with the entrance and the St George over it, faces Plaza de San Marcelo on the south side.
"""


def draw(h):
    s = h.site(0, 42.5984, -5.5707)
    part = h.part
    # The mapped outline, as (north, east) metres from the middle: NE, SE, a bend in the south front, SW, NW.
    corners = [(19.1, 8.8), (-4.8, 12.7), (-10.3, -0.2), (-16.2, -13.9), (0.6, -22.7)]
    ring = s.ring(corners)
    p = []
    # The block: half-basement, five floors and the attic under a steep hipped slate roof.
    p.append(part(ring, 0, 26.5, 9.0, 'hipped'))
    # The four corner towers: drums on corbels from the first floor up past the eaves, under conical spires.
    for a, o in (corners[0], corners[1], corners[3], corners[4]):
        p.append(part(s.circle(a, o, 2.6, 20), 6.0, 20.0))
        p.append(part(s.circle(a, o, 2.6, 20), 20.0, 31.0, 11.0, 'cone'))
    # Its mark: the south front with a tower and spire at each end, the steep roof between.
    mark = ['.#.......#.',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    # Seen from Plaza de San Marcelo: the camera looks north-northwest at the south front.
    return {'o': [ring], 'p': p, 'v': 337, 'g': mark}
