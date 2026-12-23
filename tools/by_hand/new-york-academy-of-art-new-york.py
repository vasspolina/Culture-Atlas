"""New York Academy of Art, 111 Franklin Street, Tribeca (Benjamin Warner, 1861: a five-storey Italianate store and
loft building with a marble front; the Academy bought it in 1990 and uses the whole of it; rebuilt inside by TRA
Studio after a 2001 fire, with a rooftop studio addition of 2013 to 2015 and the facade restored 2018 to 2020).

Sources: Wikipedia (architect, date, five storeys, 42,000 sq ft); TRA Studio's project page (a photograph of the
restored facade from Franklin Street, and an exploded axonometric of the works, which shows the rooftop addition as a
row of skylit ridges running from front to back, set back behind the cornice); OpenStreetMap way 250052737 (outline,
from the city's footprints, tagged with the Academy's name; height 24.3 m from the city's survey).

Published: five storeys; the outline (about 23.4 m on Franklin Street by 29.6 m deep); 24.3 m to the top of the
roof addition (city survey). Estimated from the photograph: the cornice at about 20 m (a tall ground floor behind a
colonnade, four loft storeys of about 3.8 m), the set-back of the roof addition and the number of its ridges (six).

`along` runs with the Franklin Street front, from its west corner (0) to its east corner (23.1 m); `out` runs into the
block, away from the street, to the back wall at about 29.5 m. The front faces north-east, so the camera looks
south-west.
"""


def draw(h):
    s = h.site(122.2, 40.7185534, -74.0061022)      # the west corner of the Franklin Street front
    outline = s.ring([(0, 0), (23.1, 0), (23.73, 29.21), (7.32, 29.55), (0.6, 29.68)])
    P = h.part
    parts = [
        P(outline, 0, 20.2),                                      # the marble-fronted loft block to the cornice
        P(s.box(0, 23.1, -0.5, 0.4), 19.4, 20.6),                 # the projecting cornice
    ]
    # the rooftop studios (2013-15): skylit ridges running front to back, set back behind the cornice
    a0, a1, n = 0.8, 23.0, 6
    w = (a1 - a0) / n
    for i in range(n):
        lo = a0 + i * w
        parts.append(P(s.box(lo, lo + w, 3.0, 28.4), 20.2, 24.3, 2.2, 'gabled'))
    # a lower parapet band across the front of the roof, in front of the ridges
    parts.append(P(s.box(0.3, 22.8, 0.5, 3.0), 20.2, 21.2))
    g = [
        "...........",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
    ]
    return {'o': [outline], 'p': parts, 'v': 212, 'g': g}
