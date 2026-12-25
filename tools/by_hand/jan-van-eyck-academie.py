"""Jan van Eyck Academie, Academieplein 1, Maastricht.

Frits Peutz, designed 1958, built about 1960 and opened 1961 on a former municipal works yard. The west wing was
extended south in 1965/66. Maurer United Architects renovated it in 2012-13. It is a municipal monument. Three
white-plastered wings of concrete, steel and glass stand round a courtyard that opens south: a two-storey wing on
Kakeberg, a slightly taller entrance block at its east end with the glazed stair and the main door, a short wing
running from it towards Academieplein, and a long west wing. A low round infill fills the corner inside the court.

Sources: nl.wikipedia (layout: three wings, two higher and one slightly lower, the round corner infill, entrance
on the east of the north wing); Wikimedia Commons photographs of the Kakeberg facade (RCE 20532263,
"vooraanzicht"), the entrance, the three-storey facade on the car park (RCE 20532267) and the garden.
Footprint: the OpenStreetMap / BAG outline (way 275825553, BAG year 1963), which matches the photographs and holds
the pin, kept as it is. No heights are published. These are estimates from the photographs: Kakeberg wing two tall
storeys, 9.5 m; entrance block, east and west wings three storeys, 11.5 m; corner infill 7 m. All roofs flat.

Coordinates are metres from the pin with a bearing-0 frame: along = north, out = east (pts below are (east, north)).
"""


def draw(h):
    s = h.site(0)

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    outline = [(-10.7, -38.2), (-30.0, -43.9), (-32.0, -35.3), (-28.8, -33.6), (-25.9, -33.0), (-29.0, -21.6),
               (-31.1, -22.1), (-34.0, -10.6), (-34.3, -9.2), (-32.5, -8.7), (-34.9, 0.4), (1.1, 10.1), (5.3, -5.3),
               (2.0, -6.9), (9.4, -21.7), (1.5, -25.7), (-6.4, -9.5), (-7.6, -9.7), (-9.1, -9.5), (-10.3, -9.0),
               (-11.0, -8.5), (-13.3, -10.9), (-14.0, -10.2), (-15.2, -8.5), (-15.5, -7.8), (-16.0, -6.4),
               (-22.8, -8.2), (-15.2, -36.5), (-11.9, -35.6)]
    north = [(-34.9, 0.4), (-8.0, 7.65), (-10.3, -1.0), (-16.0, -6.4), (-22.8, -8.2), (-32.5, -8.7)]
    entrance = [(-8.0, 7.65), (1.1, 10.1), (5.3, -5.3), (2.0, -6.9), (-6.4, -9.5), (-10.3, -1.0)]
    east = [(2.0, -6.9), (9.4, -21.7), (1.5, -25.7), (-6.4, -9.5)]
    infill = [(-6.4, -9.5), (-7.6, -9.7), (-9.1, -9.5), (-10.3, -9.0), (-11.0, -8.5), (-13.3, -10.9),
              (-14.0, -10.2), (-15.2, -8.5), (-15.5, -7.8), (-16.0, -6.4), (-10.3, -1.0)]
    west = [(-32.5, -8.7), (-22.8, -8.2), (-15.2, -36.5), (-11.9, -35.6), (-10.7, -38.2), (-30.0, -43.9),
            (-32.0, -35.3), (-28.8, -33.6), (-25.9, -33.0), (-29.0, -21.6), (-31.1, -22.1), (-34.0, -10.6),
            (-34.3, -9.2)]
    parts = [
        h.part(ring(north), 0, 9.5, 0, 'flat'),
        h.part(ring(entrance), 0, 11.5, 0, 'flat'),
        h.part(ring(east), 0, 11.5, 0, 'flat'),
        h.part(ring(infill), 0, 7, 0, 'flat'),
        h.part(ring(west), 0, 11.5, 0, 'flat'),
    ]
    return {
        'o': [ring(outline)],
        'p': parts,
        'v': 165,
        'g': [
            '...........',
            '.......####',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '###########',
        ],
    }
