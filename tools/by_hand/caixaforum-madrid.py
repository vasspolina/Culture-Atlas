"""CaixaForum Madrid, Paseo del Prado 36 (Herzog & de Meuron, 2001-2008, in the brick shell of the Central Electrica
del Mediodia, 1899).

The old power station's brick walls were kept, their stone base cut away so that the shell seems to float over a
covered plaza, and two storeys of rusted iron were set on top, their jagged outline taken from the roofs around. The
block stands between Calle Alameda (west), Calle Almaden (south), Calle del Cenicero (east) and an open paved strip to
Calle del Gobernador (north); its known face is the east front, seen across the plaza from Paseo del Prado with Patrick
Blanc's vertical garden on the neighbouring party wall to its right. That wall belongs to another building and is not
drawn here.

Sources: Herzog & de Meuron's project page (published: footprint 1,400 m2, 44 m long, 37 m wide, 28 m high); Spanish
Wikipedia (four storeys above ground, two of brick and two of iron; two below); Wikimedia Commons photographs
"Caixaforum Madrid 2024.jpg" (the east front from the south-east corner of the plaza), "CaixaForum, Madrid, 2016, (03)"
and "(04)" (the east front straight on), "CaixaForum, Madrid, 2016, (02)" (the gabled south front over the opening of
the covered plaza); the PNOA orthophoto (IGN) and Esri World Imagery for the roof plan. OpenStreetMap's outline (way
286816147) matches the published 44 by 37 m and the orthophoto, and is used as it is.

Estimated from the photographs, scaled on the published 28 m: the shell's lower edge 3.0 m above the plaza, the brick
cornice 13.8 m, the solid iron storey to about 19.5 to 22 m, the perforated upper volumes 24 to 25 m, and the tallest,
at the south-east corner, 28 m. The plan of the upper volumes is read from the orthophoto (a plant well cut into the
north edge, a lower strip along the west side, the tall block at the south-east corner) and from the east front; the
north half of the east front is hidden from the plaza by the garden wall's building, so its heights are a guess.

`along` runs south along the east front (Calle del Cenicero) from the north-east corner; `out` runs west, into the block.
"""


def draw(h):
    s = h.site(179.54, 40.4113007, -3.6933558)
    part = h.part
    # The south front is slanted: it runs from the south-east corner (43.49, 0) to the south-west corner (35.59, 36.74).
    def south(o):
        return 43.49 - 0.2151 * o

    def box(a0, a1, o0, o1):
        """A box whose south end is cut back to the slanted south front when a1 is None."""
        if a1 is None:
            return s.ring([(a0, o0), (south(o0), o0), (south(o1), o1), (a0, o1)])
        return s.box(a0, a1, o0, o1)

    outline = [[-3.6933558, 40.4113007], [-3.6933517, 40.41091], [-3.6937859, 40.4109784], [-3.6937774, 40.411303]]
    ring = outline + [outline[0]]
    p = []
    # Under the floating shell: the glazed entrance core and two smaller concrete cores in the covered plaza.
    p.append(part(box(14, 30, 8, 26), 0, 3.0))
    p.append(part(box(4, 11, 24, 33), 0, 3.0))
    p.append(part(box(31, 36, 6, 14), 0, 3.0))
    # The brick shell of the power station, raised off the ground, to the cornice.
    p.append(part(ring, 3.0, 13.8))
    # The solid iron storey over the whole plan.
    p.append(part(ring, 13.8, 19.5))
    # The next iron storey, leaving the plant well in the north edge and a lower strip along the west side.
    p.append(part(box(0, 6.3, 0, 13), 19.5, 22.0))
    p.append(part(box(6.3, None, 0, 30), 19.5, 22.0))
    # The perforated upper volumes, the jagged roofline seen from the plaza.
    p.append(part(box(17, 27.5, 0, 13), 22.0, 24.5))      # the lower block in the middle of the east front
    p.append(part(box(6.3, 17, 6, 26), 22.0, 24.0))       # behind the garden wall, from the roof plan
    p.append(part(box(26, None, 17, 30), 22.0, 25.0))     # the peak over the middle of the south gable
    p.append(part(box(33.5, None, 0, 17), 22.0, 28.0))    # the tall block at the south-east corner, 28 m
    # Its mark: the east front, the tall block and the lower one with the notch between, iron over brick, the gap below.
    mark = ['####.......',
            '####...###.',
            '####..####.',
            '###########',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........']
    # From the plaza at the south-east, looking west-north-west across Calle del Cenicero at the east front.
    return {'o': [ring], 'p': p, 'v': 290, 'g': mark}
