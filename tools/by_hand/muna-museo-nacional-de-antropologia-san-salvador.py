"""MUNA, Museo Nacional de Antropología Dr. David J. Guzmán, Avenida La Revolución, San Salvador (opened here in 1999).

From photographs of the entrance from the avenue that show the museum's sign on the blank block left of the steps
(Flickr, camaro27; guanacos.com; tripbucket.com), the Esri aerial view and OpenStreetMap's two footprints (the
museum and the sign block). A group of flat-roofed blocks round a raised forecourt: the blank sign block on the
left, a two-storey wing of offices on the right, the exhibition halls behind. Heights are read from the
photographs: two storeys of windows on the front wing (7.5 m), the sign block a little taller (9 m); the halls
behind are estimated at the same two storeys from the roofline seen over the front wing. `along` runs north-west
along the avenue front, `out` runs north-east towards the avenue.
"""


def draw(h):
    s = h.site(321, 13.6870101, -89.2384871)
    part = h.part
    p = []
    # The sign block, left of the steps, as OpenStreetMap outlines it.
    sign = [(-31.4, -0.6), (-18.2, 0.2), (-19.4, 20.5), (-17.0, 20.6), (-17.4, 27.3), (-25.4, 26.9), (-25.7, 30.9), (-33.1, 30.5)]
    p.append(part(s.ring(sign), 0, 9.0))
    # The front wing, right of the steps: two storeys round a small court.
    p.append(part(s.box(9.5, 18, 4, 29.5), 0, 7.5))
    p.append(part(s.box(18, 30, 18, 30.2), 0, 7.5))
    p.append(part(s.box(30, 64, 6, 32), 0, 7.5))
    # The halls behind the forecourt.
    p.append(part(s.box(-25.5, 10.5, -36.5, -5), 0, 8.5))
    p.append(part(s.box(10.5, 51, -34, -20), 0, 8.5))
    p.append(part(s.box(10.5, 26, -20, 6), 0, 7.5))
    # The low hall with four roof lights, and the wing at the north-west end.
    p.append(part(s.box(26, 42, -20, 4), 0, 6.0))
    for a in (30, 38):
        for o in (-13.5, -3.5):
            p.append(part(s.box(a - 3, a + 3, o - 3.5, o + 3.5), 6.0, 7.6, 1.6, 'pyramidal'))
    p.append(part(s.box(42, 66, -22, 6), 0, 7.5))
    p.append(part(s.box(51, 67.5, -37, -22), 0, 7.5))
    o = [(67.6, -36.8), (51.0, -37.8), (50.7, -32.0), (-24.4, -36.5), (-26.2, -6.4), (11.2, -4.2), (9.5, 23.9), (9.2, 29.2),
         (63.5, 32.4), (64.5, 15.1), (66.3, -14.5)]
    mark = ['...........',
            '####.......',
            '####..#####',
            '####..#.#.#',
            '####..#####',
            '####..#.#.#',
            '###########']
    # Seen from the avenue: the camera looks south-west at the steps, the sign block on the left.
    return {'o': [s.ring(o), s.ring(sign)], 'p': p, 'v': 231, 'g': mark}
