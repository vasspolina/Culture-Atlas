"""Villa Stiassni (Vila Stiassny), Hroznová 14, Brno-Pisárky (Ernst Wiesner, 1927 to 1929), the textile manufacturer
Alfred Stiassni's villa, later the government guest villa, run by the National Heritage Institute since 2014.

From photographs on Wikimedia Commons ("Vila Stiassni, Brno.jpg" and "Brno, Hroznová 82, Villa Stiassny (7676)" and
"(7818)" of the garden front, "Brno-Villa-Stiassny-po-rekonstrukci2015a/b" along it, "(7801)" and "Brno, Pisárky, vila
Stiassny (15)" of the entrance court, "(3)" from the park below) and Esri aerial imagery. The house is an L: a long
wing whose garden front faces the Pisárky valley to the south-southwest, and a shorter service wing running north from
its east end, so that the two hold the paved entrance court between them. Both are two storeys under one very low hip
roof with a deep coffered cornice. Along the eastern half of the garden front a single-storey block in stone stands
forward of the upper floor, a roof terrace on top, and at the east end it runs on past the service wing and ends in
an open loggia. Over the staircase hall a small attic rises through the roof under a glazed hip, seen from the court;
a big stone chimney stands where the two wings meet.

The footprint is OpenStreetMap's (RÚIAN cadastre, way 50807100, Wikidata Q9374731): the long wing 40.4 m by 13.0 m,
the forward block 3.2 m deep, the service wing 11.6 m wide and 17.2 m beyond the long wing. No heights are published;
all are estimated from the photographs, taking the garden door as 2.5 m: stone plinth 0.8 m, single-storey block and
loggia 5.8 m, main cornice 10.8 m, roof top about 12.2 m, staircase attic 12.5 m with its glass to 13.1 m (low
enough that the ridge hides it from the park, as in the photographs), chimney 13.6 m. The garage wing that stands apart to the west (way 50807101) is not drawn. `along` runs along the garden front
from west-northwest to east-southeast (bearing 115.6), from the north-east corner of the court (along 0); `out` runs
from the court toward the garden: the north wall of the long wing is at out = -2.0, its upper garden front at 11.0,
the forward block's front at 14.2, the north end of the service wing at -19.2.
"""


def draw(h):
    s = h.site(115.6, 49.1969233, 16.5731864)
    part = h.part
    p = []
    # The long wing, two storeys over its whole length up to the service wing's east face.
    p.append(part(s.box(-33.5, 0.0, -2.0, 11.0), 0, 10.2))
    # The service wing running north from its east end.
    p.append(part(s.box(-11.6, 0.0, -19.2, -2.0), 0, 10.2))
    # The deep cornice and the low hip over each wing.
    p.append(part(s.box(-34.5, 1.0, -3.0, 12.0), 10.2, 10.8))
    p.append(part(s.box(-12.6, 1.0, -20.2, -3.0), 10.2, 10.8))
    p.append(part(s.box(-34.3, 0.8, -2.8, 11.8), 10.8, 12.2, 1.4, 'hipped'))
    p.append(part(s.box(-12.4, 0.8, -20.0, -1.0), 10.8, 12.1, 1.3, 'hipped'))
    # The single-storey stone block forward of the eastern half of the garden front, a terrace on its roof.
    p.append(part(s.box(-14.1, 0.0, 11.0, 14.2), 0, 5.4))
    p.append(part(s.box(-14.3, 0.0, 11.0, 14.4), 5.4, 5.8))
    # Its continuation past the service wing: rooms at the back, the open loggia at the garden end.
    p.append(part(s.box(0.0, 6.9, 0.0, 8.2), 0, 5.4))
    p.append(part(s.box(0.0, 7.1, -0.2, 14.4), 5.4, 5.8))
    for a0, a1 in ((0.0, 0.9), (6.0, 6.9)):
        p.append(part(s.box(a0, a1, 13.3, 14.2), 0, 5.4))
    p.append(part(s.box(0.0, 6.9, 8.2, 14.2), 0, 0.8))
    # The stone plinth along the western half of the garden front.
    p.append(part(s.box(-33.7, -14.1, 11.0, 11.4), 0, 0.8))
    # The staircase attic through the roof, under its glazed hip.
    p.append(part(s.box(-30.5, -23.3, -1.0, 5.0), 11.0, 12.5))
    p.append(part(s.box(-30.6, -23.2, -1.1, 5.1), 12.5, 13.1, 0.6, 'hipped'))
    # The stone chimney where the wings meet.
    p.append(part(s.box(-12.8, -11.0, -1.6, -0.4), 10.0, 13.6))
    # The ground it covers: OpenStreetMap's outline (along, out of each corner).
    ring = [(0.0, 0.0), (6.9, 0.2), (6.8, 14.2), (-14.1, 14.1), (-14.0, 11.0), (-33.5, 11.0), (-33.6, -2.0),
            (-15.0, -2.1), (-14.9, -2.6), (-11.7, -2.7), (-11.6, -19.2), (0.0, -19.2)]
    # Its mark: the garden front, the two-storey block under its cornice, the stone block and loggia in front.
    mark = ['#########..',
            '.#######...',
            '.#.#.#.#...',
            '.#######...',
            '.##########',
            '.#.#.#.#..#',
            '.#.#.#.#..#',
            '###########']
    # The camera looks north-northeast at the garden front, as in the photographs from the lawn.
    return {'o': [s.ring(ring)], 'p': p, 'v': 35, 'g': mark}
