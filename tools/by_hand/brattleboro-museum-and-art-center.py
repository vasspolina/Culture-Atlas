"""Brattleboro Museum & Art Center, 10 Vernon Street: the former Union Station of 1915, the museum since 1972. From
Vernon Street it is one storey of rough local stone under a hipped slate roof, with a gabled stone frontispiece at
the door; behind, the ground falls a storey to the tracks, where a flat-roofed strip runs along the back and a long
flat-roofed wing carries on to the south.

The outline is OpenStreetMap's (way 320467873, which names the museum), checked against the USGS laser scan, and the
heights are measured from that scan above the street side: eaves 4.8 m, ridge 8.7 m, the frontispiece's gable 8.2 m,
the flat strip behind 5.4 m, the south wing 4.6 m. The track side stands about 4.6 m lower and is not drawn lower.
Photographs from Vernon Street with the museum's name over the door (brattleboromuseum.org views on thetravel.com,
brattbeat.com, bobolinkvermont.com) show the front as drawn. The door canopy is left out.
`along` runs south-south-east with the street front (bearing 154.7), `out` runs west-south-west, out of the front.
"""


def draw(h):
    s = h.site(154.7)
    part, box = h.part, s.box
    p = [part(s.ring([(-14.2, -9.5), (18.5, -9.5), (18.5, 2.5), (11, 2.5), (11, 4.7), (-14.2, 4.7)]), 0, 4.8),
         part(box(-14.2, 18.5, -9.5, 4.7), 4.8, 8.7, 3.9, 'hipped'),
         part(box(-4.3, 2.3, -2.4, 6.0), 0, 4.8),                         # the frontispiece
         part(box(-14.2, 18.5, -13.5, -9.5), 0, 5.4),                     # the flat strip on the track side
         part(box(18.5, 43.0, -13.5, 1.0), 0, 4.6)]                       # the south wing
    # Its gable, facing the street, drawn as five steps so that the front stays a flat wall.
    for k in range(5):
        w = 3.3 * (1 - k / 5)
        p.append(part(box(-1 - w, -1 + w, -2.4, 6.0), 4.8 + 0.68 * k, 4.8 + 0.68 * (k + 1)))
    o = s.ring([(-14.2, -13.5), (43.0, -13.5), (43.0, 1.0), (18.5, 1.0), (18.5, 2.5), (11, 2.5), (11, 4.7), (2.3, 4.7),
                (2.3, 6.0), (-4.3, 6.0), (-4.3, 4.7), (-14.2, 4.7)])
    mark = ['...........',
            '...........',
            '.....#.....',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '...........']
    return {'o': [o], 'p': p, 'v': 65, 'g': mark}
