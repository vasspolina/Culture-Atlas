"""Hauteville House, 38 Hauteville, St Peter Port, Guernsey: the tall terraced house where Victor Hugo lived in exile
from 1856 to 1870, five bays wide, with four storeys to the garden, a two-level glazed conservatory at one end of
the garden front and Hugo's glass lookout on the roof. It belongs to the City of Paris (Maisons de Victor Hugo).

Sources: OpenStreetMap's outline (way 1201190362); Esri's aerial view, for the street side and the garden;
Alamy's captioned photographs of the garden front (2W8NX41, DFXTD8, 2R83R3A).
Measured: the plan (OpenStreetMap). No height is published.
Estimated from the photographs, counting four storeys and taking the garden door as 2.1 m: cornice 10.5 m above the
garden, roof 12 m, the top of the lookout 13.8 m, the conservatory 5.8 m. The street side stands on higher ground
and shows a storey less; the drawing keeps the garden's heights all round.
`along` runs north and `out` east; the street front faces north-west, the garden front south-east.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    house = [(3.8, -11.4), (12.0, -1.4), (9.4, 0.8), (10.2, 1.8), (1.9, 8.5), (-6.8, -2.8)]
    glass = [(-6.8, -2.8), (-9.7, -0.5), (-5.6, 4.4), (-3.1, 2.4)]
    look = [(1.7, 1.4), (-0.4, 3.1), (-2.5, 0.4), (-0.4, -1.3)]
    p = [part(s.ring(house), 0, 12.0, 1.5, 'hipped'),
         part(s.ring(glass), 0, 5.8),
         part(s.ring(look), 11.0, 13.8)]
    o = [(3.8, -11.4), (12.0, -1.4), (9.4, 0.8), (10.2, 1.8), (1.9, 8.5), (-3.1, 2.4), (-5.6, 4.4), (-9.7, -0.5), (-6.8, -2.8)]
    mark = ['.....#.....',
            '....###....',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 320, 'g': mark}
