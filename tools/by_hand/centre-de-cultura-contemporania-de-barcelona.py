"""Centre de Cultura Contemporania de Barcelona (CCCB), Montalegre 5, in the old Casa de la Caritat (wings of the
eighteenth and nineteenth centuries round the Pati de les Dones); new north wing Albert Viaplana and Helio Pinon,
1991 to 1994.

OpenStreetMap outlines the building well (relation 2873579, with the Pati de les Dones as its inner ring) but stands
it at one height, 16 m, so the glass wing, the thing the CCCB is known by, was missing. The outline is kept. The three
old wings (south-west on the Placa de Joan Coromines, south-east, and north-east on the carrer de Montalegre, through
which the entrance arch leads) stand to their cornice with hipped tile roofs; the north-west wing, rebuilt by Viaplana
and Pinon to close the old U, is a glass-fronted prism 30 m high (published: Wikipedia, ca.wikipedia, Metalocus)
whose glass front, above the old roofs, folds forward over the court like an eave. Sources: Wikimedia Commons
photographs of the glass front from the court (its foot, the fold, the old wings on either side), of the court seen
from the mirador at the top of the glass wing (looking south-east, MACBA and Montjuic beyond, which fixes the glass
wing on the north-west side), and of the Montalegre and Coromines fronts. Published: 30 m. Estimated from the
photographs: old wings 18.5 m to the cornice and 22.5 m to the ridge (four floors and an attic), the fold starting
at 21 m and reaching about 4 m over the court at the top.

`along` runs north-east along the glass wing's court face, from the court's west corner (0, 0); `out` runs
south-east, across the court, which lies between along 0 and 32.4 and out 0 and 28.
"""

OUTLINE = [
    [[2.166211, 41.383795], [2.166521, 41.383969], [2.166431, 41.384059], [2.166556, 41.384141],
     [2.167078, 41.383614], [2.1665, 41.383289], [2.166192, 41.383608], [2.166196, 41.38361],
     [2.166078, 41.383718], [2.166211, 41.383795]],
    [[2.166647, 41.383843], [2.166337, 41.383668], [2.166537, 41.383466], [2.16685, 41.383639],
     [2.166647, 41.383843]],
]


def draw(h):
    s = h.site(53.0, 41.383668, 2.166337)
    part = h.part
    p = []
    eave, ridge = 18.5, 22.5
    # The old wings of the Casa de la Caritat, round three sides of the court.
    p.append(part(s.box(-14.0, 0.0, -17.6, 42.0), 0, ridge, ridge - eave, 'hipped'))      # south-west, Coromines
    p.append(part(s.box(0.0, 46.0, 28.0, 42.0), 0, ridge, ridge - eave, 'hipped'))        # south-east
    p.append(part(s.box(32.4, 46.2, -30.5, 28.0), 0, ridge, ridge - eave, 'hipped'))      # north-east, Montalegre
    # The new north-west wing: the glass front stands on the court's edge up to the fold ...
    fold, top = 21.0, 30.0
    p.append(part(s.box(0.0, 32.4, -17.6, 0.0), 0, fold))
    # ... and above it leans out over the court, in six steps to about 4 m at the top.
    n = 6
    for i in range(n):
        lo = fold + (top - fold) * i / n
        hi = fold + (top - fold) * (i + 1) / n
        p.append(part(s.box(0.0, 32.4, -17.6, 4.0 * (i + 1) / n), round(lo, 2), round(hi, 2)))
    # Its mark: the glass prism with its folded top, between the lower old wings.
    mark = ['.########..',
            '.#.#.#.##..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '#.#######.#',
            '###.#.#.###',
            '#.#######.#',
            '###.#.#.###',
            '###########']
    # Seen from the court's far side, looking north-west at the glass front.
    return {'o': OUTLINE, 'p': p, 'v': 323, 'g': mark}
