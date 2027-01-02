"""Musee Marthe Donas, 36 rue de la Montagne, Ittre.

A small whitewashed former chapel: a narrow gabled nave with a bell turret over its front, a second, shorter gabled aisle on its far
side and a flat-roofed wing beside the front. OpenStreetMap names it for the museum (way 561068606); its name is on the gable.

Sources: the Walloon Region's open laser survey of 2021-22 for every roof height and its 2024 aerial, the mapped outline for the walls
(both agree within half a metre), and photographs of the front (sennevallees.be, ittretourisme.com, museemarthedonas.be).
Measured above the yard before the front: nave ridge 5.0, eaves 3.8; aisle ridge 5.2, eaves 4.2; flat wing 3.4. Checked on a photograph
against the doors: 5.1 and 4.0. Read from that photograph alone: the turret, 6.4. The ground falls 1.1 m on the aisle's side.
Left out: a low piece behind the nave that the map shows and trees hide, and the notch at the flat wing's corner. An extension has won
a competition (openarchitectes.be); no source says that it has been started.

`along` runs south-east across the front, `out` south-west from the back to the yard, from the pin, which is in the nave.
"""


def draw(h):
    s = h.site(130, 50.651361111, 4.268138888)
    W, M, E = -3.6, -1.15, 1.3                  # the nave: its walls and ridge
    B, F = -10.5, 10.9                          # back and front
    p = [h.part(s.box(W, E, B, F), 0, 3.8), s.slope([(W, B), (W, F)], [(M, B), (M, F)], 3.8, 5.0), s.slope([(E, B), (E, F)], [(M, B), (M, F)], 3.8, 5.0),
         # aisle
         h.part(s.box(1.1, 5.1, -6.8, 6.3), 0, 4.2),
         s.slope([(1.1, -6.8), (1.1, 6.3)], [(3.1, -6.8), (3.1, 6.3)], 4.2, 5.2), s.slope([(5.1, -6.8), (5.1, 6.3)], [(3.1, -6.8), (3.1, 6.3)], 4.2, 5.2),
         # flat wing beside the front
         h.part(s.box(-7.2, W, 0.4, 9.6), 0, 3.4),
         # bell turret
         h.part(s.box(M - 0.4, M + 0.4, 9.9, 10.7), 4.7, 6.4, 0.5, 'pyramidal')]
    o = [s.ring([(W, B), (E, B), (E, -6.8), (5.1, -6.8), (5.1, 6.3), (E, 6.3), (E, F), (W, F), (W, 9.6), (-7.2, 9.6), (-7.2, 0.4), (W, 0.4)])]
    return {'o': o, 'p': p, 'v': 40, 'g': [
        '.......#...',
        '.......#...',
        '......###..',
        '.....#####.',
        '....#######',
        '######.#.##',
        '###########',
        '#.#.##.#.##',
        '#.#.##.#.##']}
