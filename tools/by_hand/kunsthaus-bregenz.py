"""Kunsthaus Bregenz, Karl-Tizian-Platz, Bregenz (Peter Zumthor, built 1990-1997): a free-standing cube clad in
etched glass shingles, with the black three-storey administration building (KUB Café Bar) beside it on the square.

Sources: OpenStreetMap (way 118761081, named Kunsthaus Bregenz, architect Peter Zumthor; way 118760624, Karl-Tizian-
Platz 1, the administration building); German Wikipedia (ground floor and three upper floors, 1990-1997, its
coordinates fall inside the mapped cube); the Commons photographs "Bregenz kunsthaus zumthor 2002 01.jpg" (the cube's
square-facing front, frontal) and "Bregenz asv2022-10 img28 Kunsthaus.jpg" (cube and café building from the square).
Both footprints are OpenStreetMap's: the cube about 25.8 by 25.2 m, the café block about 8 by 21 m. Heights are
estimates: the cube 29.5 m, from the frontal photograph (height about 1.13 times its width); the café building three
storeys, 12 m, its glazed ground floor set back under the upper two, scaled against the cube in the second photograph.
The model works in [lon, lat] directly, from the mapped rings; there is no along/out frame. The record's pin lies
about 35 m south-east of the cube, on the café building's edge of the square.
"""


def draw(h):
    part = h.part
    s = h.site(55)          # along = north-east, with the cube's square-facing front; out = south-east

    cube = [[9.7470656, 47.5050197], [9.7472612, 47.5048291], [9.7475369, 47.5049583], [9.7473412, 47.5051488]]
    cube = cube + [cube[0]]
    cafe_pts = [(13.6, 14.8), (6.8, 10.2), (18.4, -7.3), (25.3, -2.7)]   # metres east/north of the pin (OSM way)
    k = s.k

    def ll(e, n):
        return [round(s.lon + e / k, 7), round(s.lat + n / 111320, 7)]

    cafe = [ll(e, n) for e, n in cafe_pts]
    cafe = cafe + [cafe[0]]
    # The ground floor set back about 0.7 m inside the upper storeys.
    cx = sum(e for e, n in cafe_pts) / 4
    cy = sum(n for e, n in cafe_pts) / 4
    inner = [ll(cx + (e - cx) * 0.9, cy + (n - cy) * 0.94) for e, n in cafe_pts]
    inner = inner + [inner[0]]

    p = [part(cube, 0, 29.5),
         part(inner, 0, 4.3),
         part(cafe, 4.3, 12.0)]
    mark = ['#########..',
            '#.#.#.#.#..',
            '#########..',
            '#.#.#.#.#..',
            '#########..',
            '#.#.#.#.#..',
            '###########',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '###.####.##']
    # The cube's front faces south-east onto Karl-Tizian-Platz: the camera looks north-west.
    return {'o': [cube, cafe], 'p': p, 'v': 325, 'g': mark}
