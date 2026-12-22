"""Museo Nacional de Bellas Artes, Havana: the Palacio de Bellas Artes (Edificio de Arte Cubano), Trocadero between
Zulueta and Monserrate (Alfonso Rodriguez Pichardo, opened 1954; renovated and reopened 2001, when the glass
cylinder was added on the street front). The museum's second building, the Centro Asturiano on the Parque Central
(universal art), stands about 330 m to the south and is not drawn here: the record's pin lies inside this block.

Sources: OpenStreetMap relation 5305176 ("Museo Nacional de Bellas Artes", addr:street Trocadero, 4 levels), whose
outline (a block skewed by the slant of Monserrate) and inner ring (the central patio) are kept as mapped; the
photograph "Palacio de Bellas Artes de La Habana.jpg" on Wikimedia Commons (a street front: a ground-floor colonnade
of coral stone, two upper storeys of white vertical fins over stone panels with ribbon windows, a flat parapet, a
tall mirrored glass cylinder standing in the front, the bronze sculpture on a bracket at the far corner).
Published: the dates, the four levels, the address. Estimated from the photograph's proportions: the block 19 m to the
parapet, the glass cylinder 22 m high and 9 m across. Where on the front the cylinder stands is estimated (from the
one photograph: about a third of the way along from the Monserrate end of the Trocadero front); the colonnade and
fins are not drawn.
`along` runs north-north-east up Zulueta from the block's south-west corner (23.13967, -82.357846), `out` to its right,
east-south-east along Animas towards Monserrate, in metres.
"""


def draw(h):
    s = h.site(19.3, 23.13967, -82.357846)
    part = h.part

    def south(o):               # the Animas front, along at a given out
        return 12.8 * o / 69.9

    def north(o):               # the Trocadero front
        return 92.8 + 7.9 * o / 36.2 if o <= 36.2 else 100.7 + 8.1 * (o - 36.2) / 37.1

    def east(a):                # the Monserrate front, out at a given along
        return 69.9 + 3.4 * (a - 12.8) / 96.0

    H = 19.0
    p = []
    # Four ranges round the central patio (24.1..45 out, 28.4..75.6 along).
    p.append(part(s.ring([(south(0), 0), (north(0), 0), (north(24.1), 24.1), (south(24.1), 24.1)]), 0, H))
    p.append(part(s.ring([(south(45), 45), (north(45), 45), (108.8, 73.3), (12.8, 69.9)]), 0, H))
    p.append(part(s.ring([(south(24.1), 24.1), (28.4, 24.1), (32.9, 45), (south(45), 45)]), 0, H))
    p.append(part(s.ring([(71.8, 24.1), (north(24.1), 24.1), (north(45), 45), (75.6, 45)]), 0, H))
    # The mirrored glass cylinder on the Trocadero front.
    o = 50.0
    p.append(part(s.circle(north(o) - 1.0, o, 4.5, 24), 0, 22.0))

    outline = [[-82.357846, 23.13967], [-82.35716, 23.139571], [-82.356819, 23.140375], [-82.357187, 23.140416],
               [-82.357546, 23.140457], [-82.357846, 23.13967]]
    g = ['...........',
         '......##...',
         '#####.##.##',
         '#.#.#.##.#.',
         '#####.##.##',
         '#.#.#.##.#.',
         '#####.##.##',
         '#.#.#.##.#.',
         '#.#.#.##.#.',
         '#####.#####',
         '...........']
    return {'o': [outline], 'p': p, 'v': 200, 'g': g}
