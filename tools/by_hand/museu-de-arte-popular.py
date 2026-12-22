"""Museu de Arte Popular, Belém, Lisbon (Veloso Reis Camelo and João Simões, 1940, as the pavilion of the Popular Life
section of the Exposição do Mundo Português; made a museum to Jorge Segurado's design, opened 15 July 1948).

From photographs on Wikimedia Commons: the whole east front seen from the top of the Padrão dos Descobrimentos ("View
from Padrão dos Descobrimentos (4) - Jul 2008.jpg"), the south end and the river walk from the same height ("Lisboa -
Museu de Arte Popular em Belém.jpg"), the entrance front close up ("Museu Arte Popular.jpg"), the north-east ochre block
("Museu de Arte Popular, Belém, Lisboa 01.jpg") and the blank west wall of the hall with the tower behind ("Museu de
Arte Popular 8283.jpg"); and the Portuguese Wikipedia article. A tall white hall with the glazed entrance between two
lower ochre blocks under low hipped roofs faces the dock to the east; three gables rise behind the hall's parapet; a
lower wing runs back west on the south side, a lower block round a small court on the north side, with a little square
tower with a pyramid roof where it meets the hall.
The footprint is OpenStreetMap's outline (relation 18302021), which is right and squared to within 0.2 m; the parts
follow its corners. No heights are published (OpenStreetMap gives 3 m); estimated from the photographs, scaled by the
doors and the cars: the hall 11 m to its parapet and 12.8 m to its gables, the ochre blocks 7.5 m to the eaves and
9.5 m to the ridge, the south wing 7 m and 8.8 m, the north block 6.5 m, the tower 13.5 m. The tower's place and size
(5 by 5 m) are estimated from two photographs only.
`along` runs north-north-west (bearing 346.8) with the entrance front; `out` runs square to it toward the dock (east).
"""


def draw(h):
    s = h.site(346.8, 38.69366, -9.20837)
    part = h.part
    p = []

    # The hall: glazed entrance front recessed 4 m, three gables behind the parapet, ridges running back from the front.
    p.append(part(s.box(-13.8, 10.0, -7.6, 16.7), 0, 11.0))
    for a0, a1 in ((-13.0, -5.2), (-5.2, 2.6), (2.6, 9.2)):
        p.append(part(s.box(a0, a1, -6.8, 15.9), 10.5, 12.8, 2.3, 'gabled'))

    # The two ochre blocks on the front, under low hipped roofs.
    p.append(part(s.box(10.0, 29.6, -4.4, 20.8), 0, 9.5, 2.0, 'hipped'))
    p.append(part(s.box(-33.3, -13.8, 0.5, 20.5), 0, 9.5, 2.0, 'hipped'))

    # The south wing, running back west under two parallel roofs.
    p.append(part(s.box(-37.4, -27.0, -39.9, 0.5), 0, 8.8, 1.8, 'hipped'))
    p.append(part(s.box(-27.0, -16.5, -39.9, 0.5), 0, 8.8, 1.8, 'hipped'))
    p.append(part(s.box(-40.2, -37.4, -39.9, -23.9), 0, 6.0))
    p.append(part(s.box(-16.5, -13.8, -7.7, 0.5), 0, 7.0))

    # The north side: a link behind the hall, a low block round a small court, the tower at their corner.
    p.append(part(s.box(10.0, 23.2, -19.4, -4.4), 0, 7.0))
    p.append(part(s.box(13.2, 49.0, -39.3, -35.1), 0, 6.5))
    p.append(part(s.box(13.2, 49.0, -23.4, -19.3), 0, 6.5))
    p.append(part(s.box(13.2, 33.3, -35.1, -23.4), 0, 6.5))
    p.append(part(s.box(44.9, 49.0, -35.1, -23.4), 0, 6.5))
    p.append(part(s.box(14.0, 19.0, -25.0, -20.0), 0, 13.5, 2.0, 'pyramidal'))

    o = s.ring([(29.6, 20.8), (10.0, 20.8), (10.0, 16.7), (-13.8, 16.7), (-13.8, 20.5), (-33.3, 20.5), (-33.3, 0.5),
                (-37.4, 0.5), (-37.4, -23.9), (-40.2, -23.9), (-40.2, -39.9), (-16.5, -39.9), (-16.5, -7.7),
                (13.1, -7.6), (13.2, -39.3), (49.0, -39.3), (49.0, -19.3), (23.2, -19.4), (23.2, -4.4), (29.6, -4.4)])
    g = ['...........',
         '...#.#.#...',
         '..#######..',
         '###.#.#.###',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [o], 'p': p, 'v': 257, 'g': g}
