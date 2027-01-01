"""Le Centre, Lobozounkpa (Abomey-Calavi, Benin): the arts centre's house and, along its north side, the long white
Petit Musee de la Recade by Rene Bouchara, opened in 2015.

Which plot: OpenStreetMap names the house "Centre Arts et Culture" (way 802495217), the name Galerie Vallois, which paid
for it, also uses. It lies south of the La Plenitude school, as the press describes the way there. The view over the street
wall on lecentre-benin.com shows the same plot as Esri's aerial: a lawn quartered by two paths, the house with its stepped
front, and the museum's long wall behind it on the north.

Measured: the house outline is OpenStreetMap's and agrees with the aerial. The museum is read from the aerial only
(31 by 6 m, to about 1 m, hazy picture). Heights are read from the centre's photographs: the museum 4.7 m, from its door
taken as 2.4 m and the three steps; the house 3.9 m, by proportion to the museum. The depth of the veranda is estimated.
Left out, because no picture shows their outlines clearly: the small cafe by the gate, the canopy over the museum door and
the sheds to the south and east.

`along` runs from the lawn front of the house (0) to its back (13.8), bearing 116.3; `out` runs from its north wall (0)
to its south end (18.4).
"""


def draw(h):
    s = h.site(116.3, 6.3861 + 20.2 / 111320, 2.3187 - 18.7 / 110629)
    part = h.part
    p = []
    # The museum: one flat-roofed bar, and the steps to its door.
    p.append(part(s.box(-3, 28, -11.5, -5.5), 0, 4.7))
    for i in range(3):
        p.append(part(s.box(9.0 + 0.35 * i, 13.5 - 0.35 * i, -5.5, -3.6 - 0.35 * i), 0.15 * i, 0.15 * (i + 1)))
    # The house, and its veranda under the same roof on the lawn side.
    p.append(part(s.ring([(0, 0), (13.8, 0), (13.8, 18.4), (5.1, 18.4), (5.1, 10.4), (0, 10.4)]), 0, 3.9))
    p.append(part(s.box(3.1, 5.1, 10.4, 18.4), 3.2, 3.9))
    for o in (12.8, 15.4, 18.1):
        p.append(part(s.box(3.2, 3.5, o, o + 0.3), 0, 3.2))
    # Its mark: the museum's wall with its tall slits and the door between them.
    mark = ['...........',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '#.#######.#',
            '#####.#####',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    o = [s.box(-3, 28, -11.5, -5.5), s.ring([(0, 0), (13.8, 0), (13.8, 18.4), (3.1, 18.4), (3.1, 10.4), (0, 10.4)])]
    return {'o': o, 'p': p, 'v': 75, 'g': mark}
