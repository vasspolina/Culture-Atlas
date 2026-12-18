"""Museum of the Communist Party of China, Beichen East Road and Datun North Road, Beijing (Beijing Institute of
Architectural Design; opened June 2021).

From four photographs on Wikimedia Commons ("Museo del Partido Comunista de China 01.jpg" and "02.jpg",
"20240810 150218 Beijing.jpg", "Museum of the Communist Party of China (20211123140738).jpg": the west front and its
south end, seen from the southwest), the Wikipedia article (the plan is the character 工; colonnades on all four
sides, six columns on the north and south ends) and the Beijing News report on the opening (visitors enter from
the west; the five sculpture groups stand on the west square, as in "02.jpg").
The plan is OpenStreetMap's (way 955695642 and its parts), squared up and made symmetric: 203 m north to south,
82 m across the end blocks, 76 m across the waist, the glazed walls 3 m behind the column lines. The overall
height, 50 m to the top of the attic, is OpenStreetMap's (the Beijing government's museum page gives seven floors above ground). Estimated
from the photographs, in proportion to it: the stone body to the cornice 39 m (OpenStreetMap: 35 m), the attic over
it about a quarter of the body's height, the columns about 22 m tall on a 1.5 m podium, 14 of them on each long side (the
photographs show 14 on the west waist; Wikipedia gives 28 for each side), about 2.2 m thick; the attic set back
1.5 m behind the cornice. OpenStreetMap's two inner parts at 58 m and 60 m are left out: nothing stands above the
attic in the photographs but its row of flagpoles.
`along` runs north along the building's long axis (bearing 357.8, as the Olympic axis turns); `out` runs east.
"""


def draw(h):
    s = h.site(357.8)
    part = h.part
    ca, co = -0.5, -2.2           # the middle of the plan, from the pin
    def box(a0, a1, o0, o1):
        return s.box(ca + a0, ca + a1, co + o0, co + o1)
    L, E, W, G = 101.5, 41.2, 38.0, 35.0      # half length; half widths: end blocks, waist, glazed wall
    bar = 37.0                                # length of each end block
    col, body, attic = 23.5, 39.0, 50.0       # top of the columns, the stone body, the attic
    p = []
    # The waist: the glazed wall behind the long colonnades, the short solid pieces at either end of each colonnade,
    # and the stone wall above the columns, flush with the column line.
    w = L - bar
    p.append(part(box(-w, w, -G, G), 0, col))
    for a0, a1 in ((-w, -57.5), (57.5, w)):
        p.append(part(box(a0, a1, -W, W), 0, col))
    p.append(part(box(-w, w, -W, W), col, body))
    # The podium the long colonnades stand on, with its steps.
    for o0, o1 in ((-W - 4.0, -W + 1.0), (W - 1.0, W + 4.0)):
        p.append(part(box(-57.5, 57.5, o0, o1), 0, 1.5))
    # The end blocks (the bars of the 工): the stone mass, the two plain corner piers framing the six-column
    # portico on the end, and the band above the portico.
    for sgn in (1, -1):
        a_in, a_face, a_out = sgn * w, sgn * (L - 3.0), sgn * L
        lo, hi = min(a_in, a_face), max(a_in, a_face)
        p.append(part(box(lo, hi, -E, E), 0, body))
        lo2, hi2 = min(a_face, a_out), max(a_face, a_out)
        p.append(part(box(lo2, hi2, -E, -30.5), 0, col))
        p.append(part(box(lo2, hi2, 30.5, E), 0, col))
        p.append(part(box(lo2, hi2, -E, E), col, body))
    # The attic, set back behind the cornice, in the same 工.
    p.append(part(box(-L + 1.5, -w, -E + 1.5, E - 1.5), body, attic))
    p.append(part(box(w, L - 1.5, -E + 1.5, E - 1.5), body, attic))
    p.append(part(box(-w - 1.0, w + 1.0, -W + 1.5, W - 1.5), body, attic))
    # The columns: 14 down each long side, 6 across each end.
    r = 1.1
    for i in range(14):
        a = ca + (i - 6.5) * 8.2
        for o in (-W + r, W - r):
            p.append(part(s.circle(a, co + o, r, 8), 1.5, col))
    for i in range(6):
        o = co + (i - 2.5) * 10.2
        for a in (-L + r, L - r):
            p.append(part(s.circle(ca + a, o, r, 8), 0.5, col))
    # The ground it covers: the 工, columns and podium within it.
    o = s.ring([(ca + a, co + b) for a, b in (
        (-L, -E), (-w, -E), (-w, -W - 4.0), (w, -W - 4.0), (w, -E), (L, -E),
        (L, E), (w, E), (w, W + 4.0), (-w, W + 4.0), (-w, E), (-L, E))])
    # Its mark: the west front, the colonnade between the plain end blocks, the attic and its flags.
    mark = ['.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the west square, a little from the south, as in the photographs: the camera looks east-northeast.
    return {'o': [o], 'p': p, 'v': 65, 'g': mark}
