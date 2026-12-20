"""Cap Moderne, Roquebrune-Cap-Martin: Villa E-1027 (Eileen Gray with Jean Badovici, 1926-1929), with Le Corbusier's
Cabanon (1952), Thomas Rebutato's snack bar L'Etoile de Mer (1949) and the five Unites de camping (1956-1957) beside it.

Sources: OpenStreetMap (cadastre outlines: way 138590512, "Villa E-1027", with its sea-side balcony strip 138587485,
wall=no; 138596959 "Cabanon de Le Corbusier"; 138597066, the shack that adjoins the Cabanon, the Etoile de Mer;
138598512, a 12 by 3 m block on the terrace next to the bar, taken here for the camping units); Wikidata Q627266 (its
coordinates agree with the outline); the Commons photographs "Buildings in Cap-Martin.jpg" and "Sea shore at
Roquebrune.jpg", both from the sea; written accounts (an L-shaped, flat-roofed villa of two levels on slender pilotis,
the lower floor only under the main bedroom, a tiled terrace between the pilotis, a long sea-facing balcony; timber
camping units of about 8 m2 each on concrete pilotis). Published: the plan shape (L), the 3.66 m square Cabanon,
five units of about 8 m2. Estimated from the photographs: every height (floors at 2.7 m, roof at 5.8 m, the glazed
stair cap to about 7 m, the Cabanon and the bar about 3 m), the pilotis' places, and the units' split of the block.
The house is built into a slope; the back wing stands on the upper ground at the main floor's level, drawn here solid
from the ground.

`along` runs with the sea facade from its northwest end (bearing 126); `out` runs square to it, positive toward the
sea (southwest). The villa's sea face is at out = 0, its back at out = -10.1; it runs from along = 0 to 18.1.
"""


def draw(h):
    s = h.site(126, 43.7599265, 7.4630445)
    part = h.part
    p = []
    # The villa. Ground level: the pilotis under the living room, and the closed lower floor under the bedroom (east).
    for a in (1.5, 5.5, 9.5):
        for o in (-2.3, -6.9):
            p.append(part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 2.7))
    p.append(part(s.box(1.2, 13.5, -7.2, -6.0), 0, 2.7))           # the wall against the slope behind the terrace
    p.append(part(s.box(13.5, 18.1, -7.2, 0), 0, 2.7))             # the lower floor under the bedroom
    # The main floor: the long living room and, at the east end, the bedroom that comes forward to the sea line.
    p.append(part(s.box(1.2, 18.1, -7.2, -2.0), 2.7, 5.8))
    p.append(part(s.box(13.5, 18.1, -2.0, 0), 2.7, 5.8))
    # The back wing (kitchen and service), on the upper ground.
    p.append(part(s.box(11.6, 18.1, -10.1, -7.2), 0, 5.4))
    # The balcony along the living room: a thin slab and its rail.
    p.append(part(s.ring([(0, 0), (13.5, 0), (13.5, -2.0), (1.2, -2.0), (1.2, -3.3), (0, -3.3)]), 2.5, 2.8))
    p.append(part(s.box(0, 13.5, -0.08, 0), 2.8, 3.8))
    p.append(part(s.box(0, 0.08, -3.3, 0), 2.8, 3.8))
    # The roof terrace: a low rail round its edge and the glazed cap over the spiral stair.
    p.append(part(s.box(1.2, 18.1, -2.08, -2.0), 5.8, 6.7))
    p.append(part(s.box(13.5, 18.1, -0.08, 0), 5.8, 6.7))
    p.append(part(s.circle(11.0, -5.8, 1.0, 20), 5.8, 7.0, 0.6, 'dome'))

    # Le Cabanon, the Etoile de Mer against it, as the cadastre outlines them; single-pitched roofs.
    p.append(part(s.ring([(37.1, -12.9), (41.3, -12.0), (42.3, -16.0), (38.0, -16.9)]), 0, 3.0, 0.4, 'skillion'))
    p.append(part(s.ring([(37.1, -12.9), (37.8, -16.5), (28.9, -18.4), (28.3, -15.2)]), 0, 3.0, 0.4, 'skillion'))
    # The five camping units in a row on the terrace beside the bar, each on concrete pilotis.
    c0, c1, c2, c3 = (11.6, -18.7), (23.5, -15.2), (24.4, -18.2), (12.5, -21.7)
    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i in range(5):
        t0, t1 = i / 5 + 0.01, (i + 1) / 5 - 0.01
        ring = s.ring([lerp(c0, c1, t0), lerp(c0, c1, t1), lerp(c3, c2, t1), lerp(c3, c2, t0)])
        p.append(part(ring, 0.6, 3.2))

    villa = [(0, 0), (18.1, 0), (18.1, -10.1), (11.6, -10.1), (11.5, -7.3), (1.2, -7.2), (1.2, -3.3), (0, -3.3)]
    o = [s.ring(villa),
         s.ring([(37.1, -12.9), (41.3, -12.0), (42.3, -16.0), (38.0, -16.9)]),
         s.ring([(37.1, -12.9), (37.8, -16.5), (28.9, -18.4), (28.3, -15.2)]),
         s.ring([c0, c1, c2, c3])]
    # The mark: the long white house from the sea, its balcony rail, the main floor on thin pilotis, the closed end.
    mark = ['.......#...',
            '###########',
            '#.........#',
            '#.........#',
            '###########',
            '########.##',
            '.#...#..###',
            '.#...#..###',
            '###########']
    # Seen from the sea, as in the photographs: the camera looks northeast at the southwest face.
    return {'o': o, 'p': p, 'v': 36, 'g': mark}
