"""Fundacion PROA, Avenida Don Pedro de Mendoza 1929, La Boca, Buenos Aires: the foundation's own building on the
Vuelta de Rocha, across from the end of Caminito (an Italianate house of the late nineteenth century, turned into an
art centre by Caruso-Torricella of Milan in 1996 and enlarged by the same office in 2008).

The record is an organisation; it is drawn at the one building it runs and is known by, which OpenStreetMap names
"Fundacion Proa" (way 151077351, wikidata Q16570011) and which the pin sits on.

Sources: the Spanish Wikipedia article (three floors, the restored Italianate front with a glass front added on each
side in 2008, a terrace and restaurant on top) and three Wikimedia Commons photographs: "Fachada del edificio de
Fundacion Proa, La Boca.jpg" (the whole front, square on), "CasaPROA-LaBoca.jpg" (the front and its north glass corner
from the plaza) and "Barrio de La Boca (6777321100).jpg" (the north glass block and the Italianate front close up).
They show a white two-storey Italianate front of five bays with a cornice and balustered balconies; above it, set
back, a fully glazed top floor under a thin flat roof that overhangs; at the north end a three-storey glass block
with a white frame (the entrance, "PROA" on it); at the south end a white block with a tall glass strip, standing
a little higher.

Published: three floors. Plan positions come from the mapped outline, which fits the photographs (a front about 42 m
long on the avenue, the lot about 40 m deep), and it is kept as the outline. Estimated from the photographs (door
heights and people): the Italianate front 11 m, the glazed top floor 11 to 15 m set back 3 m, the north glass block
13.5 m, the south block 14.5 m, the galleries behind the front 10 m. The back halls are not seen in any photograph
and are drawn at one estimated height.

`along` runs north-north-east (bearing 15.6) along the front on the avenue, from the south end of the Italianate front
(along 0) to the north corner (along 33); `out` runs east-south-east, towards the avenue and the Riachuelo, so the
building lies at negative out. The camera looks west-north-west at the front.
"""

OUTLINE = [
    [-58.3623938, -34.6401396], [-58.3623775, -34.6401168], [-58.3623379, -34.6400613], [-58.3622948, -34.6400012],
    [-58.3622463, -34.6399333], [-58.3623347, -34.6397734], [-58.3621736, -34.639709], [-58.3620469, -34.6396584],
    [-58.36184, -34.6395757], [-58.361937, -34.6398604], [-58.361937, -34.6399399], [-58.362029, -34.6399925],
    [-58.3621165, -34.6400425], [-58.3622805, -34.6401364], [-58.3623576, -34.6401804], [-58.3623938, -34.6401396],
]


def draw(h):
    s = h.site(15.6, -34.6398604, -58.361937)        # the south end of the Italianate front, on the avenue
    o = [[list(p) for p in OUTLINE]]
    sw = s.of([-58.361937, -34.6399399])              # the south corner on the avenue
    se = s.of([-58.362029, -34.6399925])              # where the south side turns
    p = []
    # back halls over the whole lot, at one height
    p.append(h.part(o[0], 0, 8.0, 0, 'flat'))
    # the Italianate front, two storeys, cornice and parapet
    p.append(h.part(s.box(0, 25, -12, 0), 0, 10.0, 0, 'flat'))
    p.append(h.part(s.box(-0.2, 25.2, -12, 0.3), 10.0, 11.0, 0, 'flat'))
    # the glazed top floor, set back, and its thin overhanging roof
    p.append(h.part(s.box(0.5, 24.5, -24, -3), 11.0, 14.4, 0, 'flat'))
    p.append(h.part(s.box(-0.5, 25.5, -25, -2), 14.4, 15.0, 0, 'flat'))
    # galleries behind the front
    p.append(h.part(s.box(0, 25, -26, -12), 0, 10.0, 0, 'flat'))
    # the north glass block, three storeys, the entrance
    p.append(h.part(s.box(25, 33, -18, 0), 0, 13.5, 0, 'flat'))
    # the south block: white, a tall glass strip; a little higher
    p.append(h.part(s.ring([sw, (0, 0), (0, -14), (se[0], -14), se]), 0, 14.5, 0, 'flat'))
    p.append(h.part(s.box(se[0] + 1, -1, -12, -4), 14.5, 16.0, 0, 'flat'))
    g = [
        '...........',
        '..#######..',
        '#.#.....#.#',
        '#.#######.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 285.6, 'g': g}
