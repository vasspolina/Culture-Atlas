"""Gartenpalais Liechtenstein, Vienna (Domenico Egidio Rossi, begun 1688 in OpenStreetMap's record): the garden palace in the
Rossau, a square block with a deep notch in each side, a higher roof over the Hercules Hall, and low curved wings holding
the forecourt.

Plan and heights are measured from Austria's open lidar (BEV surface and terrain models, 1 m cells, 15 Sept 2024) with
OpenStreetMap's outline; the shapes are checked against photographs of the court front and the garden front and the aerial
picture. From the court, 162 m above the sea: cornice 23 m, ridges 27.5, the middle roof 33, the low wings 6. The link
roofs in the side notches are 9 m. Chimneys and dormers are left out.
`along` runs east-north-east with the court front (bearing 74.8), `out` runs south-south-east, over the forecourt.
"""


def draw(h):
    s = h.site(74.8, 48.2225, 16.3594)
    b, part, ring = s.box, h.part, s.ring
    block = ring([(-19.4, 11.8), (3.4, 11.8), (3.4, 12.6), (33.1, 12.6), (33.1, 11.8), (55.1, 11.8), (55.1, -2.9), (45.4, -2.9), (45.4, -16.4), (55.3, -16.4), (55.3, -31.1),
                  (29.7, -31.1), (29.7, -25.4), (7.2, -25.4), (7.2, -31.3), (-19.3, -31.3), (-19.3, -16.3), (-9.0, -16.3), (-9.0, -3.0), (-19.4, -3.0)])
    p = [
        part(block, 0, 23.0),
        part(b(-13.2, -9.0, -16.3, -3.0), 0, 9.0),
        part(b(45.4, 48.7, -16.4, -2.9), 0, 9.0),
        # The roofs: the court range, the garden range with its two pavilions, the two cross ranges, the hall in the middle.
        part(b(-19.4, 55.1, -2.9, 11.8), 23.0, 27.5, 4.5, 'hipped'),
        part(b(-19.3, 7.2, -31.3, -16.3), 23.0, 28.0, 5.0, 'hipped'),
        part(b(29.7, 55.3, -31.1, -16.4), 23.0, 28.0, 5.0, 'hipped'),
        part(b(0.0, 37.0, -25.4, -13.0), 23.0, 27.3, 4.3, 'hipped'),
        part(b(-9.0, 3.5, -31.0, 11.5), 23.0, 27.3, 4.3, 'hipped'),
        part(b(33.0, 45.4, -31.0, 11.5), 23.0, 27.5, 4.5, 'hipped'),
        part(b(4.5, 32.0, -11.5, 12.6), 23.0, 33.0, 10.0, 'hipped'),
        # The attic step under the middle roof on the court side.
        part(b(3.4, 33.1, 11.0, 12.6), 23.0, 24.0),
        # The low wings round the forecourt and along the street.
        part(ring([(68.0, 58.3), (70.3, 50.5), (68.6, 49.6), (75.0, 20.5), (54.1, 20.0), (54.4, 27.1), (53.4, 35.4), (51.3, 42.0), (48.1, 48.2), (60.7, 56.1)]), 0, 6.0),
        part(ring([(-27.1, 57.9), (-12.5, 47.7), (-15.8, 41.2), (-18.2, 32.8), (-18.9, 26.7), (-18.7, 20.4), (-40.4, 19.9)]), 0, 6.0),
        part(ring([(-38.5, 20.0), (-38.8, -2.5), (-46.9, -2.4), (-47.1, -17.3), (-38.8, -17.4), (-39.0, -40.8), (-58.9, -40.5), (-50.7, -13.8), (-40.4, 19.9)]), 0, 6.3),
    ]
    outline = [ring([(-19.4, 11.8), (3.4, 11.8), (3.4, 12.6), (33.1, 12.6), (33.1, 11.8), (55.1, 11.8), (55.1, -2.9), (48.7, -2.9), (48.7, -16.4), (55.3, -16.4), (55.3, -31.1),
                     (29.7, -31.1), (29.7, -25.4), (7.2, -25.4), (7.2, -31.3), (-19.3, -31.3), (-19.3, -16.3), (-13.2, -16.3), (-13.2, -3.0), (-19.4, -3.0)])] + [q[0][0] for q in p[-3:]]
    # The court front: the raised roof in the middle, two rows of windows, the arches of the hall below.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.....#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 345, 'g': mark}
