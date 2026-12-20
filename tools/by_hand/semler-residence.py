"""Semler Residence (Semlerova rezidence), Klatovská třída 721/110, Pilsen: an apartment house built in 1923 for
Škoda clerks, bought by Oskar and Jana Semler about 1932 and partly remodelled as their three-storey apartment,
1932 to 1934, by Heinrich Kulka to a concept by Adolf Loos. The Plzeň Region owns the whole house and the Gallery of
West Bohemia runs all of it (the apartment tour, visitor centre, café, architecture study centre, offices), so the
whole building is drawn.

Sources: OpenStreetMap (RÚIAN building way 51498454, 'Loosovy interiéry - Semlerova rezidence', 4 levels, with the
'Café Semler' part in its east end) and the photographs by Petr Polák published with the 2022 reopening on
archiweb.cz: the south garden front seen from Hruškova, the south-east corner from the Klatovská gate, the west end
with Kulka's ground-floor glazed box, and the courtyard on the north with the round stair tower and entrance block.

The house stands free in a garden on the corner of Klatovská třída (east) and Hruškova (south). Massing:
- a three-storey block on a raised basement, 35.7 m along the south front and 17.4 m deep (the mapped outline, kept as
  it is); polygonal corner bays on the east and west ends; a light court cut into the north side;
- a tiled hipped roof with its ridge running east-west, and three pediment gables on the south front: one over each of
  the two shallow risalits and a wider, lower one in the middle;
- Kulka's additions: a flat-topped box on the west end with a long window at the hall level, and in the north court
  a round-cornered stair tower that rises above the eaves and a one-storey entrance block in front of it.
No heights are published: all are estimated from the photographs, scaled from the 35.7 m south front: walls to the
main cornice 13.3 m, ridge 19.2 m, gable apexes 17.1 m, chimneys 20 m, stair tower 15.5 m, west box 7.5 m, entrance
block 4.3 m. The west box (about 8 m wide, 2.4 m out) and the entrance block are not in the mapped outline and are
placed from the photographs.

Frame: origin at 49.7332 N, 13.36968 E (inside the house); `along` runs east along the south front (bearing 92.2,
square to the mapped walls); `out` is square to it, positive towards Hruškova (south). Below, `n` = -out (north).
"""

OUTLINE = [[13.3694257, 49.7332722], [13.3694399, 49.7332807], [13.3694404, 49.7332882], [13.3694471, 49.7332881],
           [13.3694483, 49.7333072], [13.369463, 49.7333067], [13.369463, 49.7333077], [13.3696528, 49.7333007],
           [13.3696508, 49.733269], [13.3696542, 49.7332689], [13.3696545, 49.7332721], [13.3696924, 49.7332711],
           [13.3696922, 49.7332676], [13.3696982, 49.7332671], [13.3697027, 49.7332644], [13.3697038, 49.73326],
           [13.3697033, 49.7332439], [13.3697136, 49.7332437], [13.3697127, 49.7332295], [13.3697446, 49.7332289],
           [13.3697446, 49.7332305], [13.3697637, 49.7332397], [13.3697668, 49.733298], [13.3699016, 49.7332947],
           [13.3699004, 49.7332763], [13.3699068, 49.7332761], [13.3699063, 49.7332681], [13.3699209, 49.733258],
           [13.3699192, 49.7332328], [13.3699042, 49.733225], [13.3699025, 49.7331931], [13.3699162, 49.7331834],
           [13.3699139, 49.7331572], [13.3699001, 49.7331481], [13.3698997, 49.733141], [13.3698334, 49.7331428],
           [13.3698331, 49.733138], [13.36976, 49.7331399], [13.3697603, 49.7331439], [13.3695732, 49.7331488],
           [13.3695729, 49.7331449], [13.3694997, 49.7331469], [13.3694999, 49.7331508], [13.3694336, 49.7331527],
           [13.3694343, 49.7331598], [13.3694211, 49.7331687], [13.3694257, 49.7332722]]   # way 51498454


def draw(h):
    s = h.site(92.2, 49.7332, 13.36968)
    P = h.part

    def B(a0, a1, n0, n1):
        return s.box(a0, a1, -n1, -n0)

    # the outline with Kulka's west box spliced into the west wall (between the last two corners)
    box = [s.at(-18.6, 1.4), s.at(-21.0, 1.4), s.at(-21.0, -6.6), s.at(-18.6, -6.6)]
    outline = OUTLINE[:-1] + box + [OUTLINE[0]]

    # stair tower in the north court: round north-east corner (radius 1.5 m)
    import math
    tower = [(-2.4, -3.4), (1.5, -3.4), (1.5, -6.4)]
    tower += [(0.0 + 1.5 * math.cos(math.radians(d)), -6.4 - 1.5 * math.sin(math.radians(d))) for d in range(15, 91, 15)]
    tower += [(-2.4, -7.9)]

    parts = [
        P(OUTLINE, 0, 13.3),                                        # the house, to the main cornice
        P(B(-17.8, 16.3, -6.0, 4.8), 13.3, 19.2, 5.9, 'hipped'),     # main roof over the south range
        P(B(-17.8, -2.4, 3.4, 11.3), 13.3, 17.6, 4.3, 'hipped'),     # roof of the north-west range
        P(B(5.8, 16.3, 3.4, 11.1), 13.3, 17.6, 4.3, 'hipped'),       # roof of the north-east range
        P(B(-13.0, -7.2, -6.4, 0.0), 13.3, 17.1, 3.8, 'gabled'),     # west risalit gable
        P(B(5.7, 11.6, -6.4, 0.0), 13.3, 17.1, 3.8, 'gabled'),       # east risalit gable
        P(B(-3.8, 5.0, -6.0, 3.5), 13.3, 17.1, 3.8, 'gabled'),       # wide middle gable
        P(s.ring(tower), 0, 15.5),                                  # Kulka's stair tower
        P(B(2.2, 5.8, 3.4, 7.4), 0, 4.3),                           # entrance block in the court
        P(B(-21.0, -18.6, -1.4, 6.6), 0, 7.5),                      # Kulka's glazed box on the west end
    ]
    for a in (-8.0, -3.2, 3.5, 9.2, 13.2):                          # chimneys along the ridge
        parts.append(P(B(a - 0.45, a + 0.45, 0.3, 1.2), 16.5, 20.0))

    mark = [
        '..#..#..#..',
        '.#########.',
        '###########',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
    ]
    return {'o': [outline], 'p': parts, 'v': 0, 'g': mark}
