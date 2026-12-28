"""SCAD Museum of Art, 601 Turner Boulevard, Savannah, Georgia, by Sottile & Sottile, Lord Aeck and Dawson
Architects (architects from ArchDaily).

A very long, low hall behind the old brick wall of a railway depot, with a lower gallery along its courtyard side. One tall
glass lantern hangs over the pavement above the street door; on the courtyard side an open porch marks the second entrance.

Measured, from the USGS laser scan of 2018 (GA_Statewide_B5_2018), in metres above the pavement of Turner Boulevard at the
street door (the street rises 0.9 m towards the east; the courtyard lies 0.7 m lower): every wall line, the hall 9.6, the
gallery 5.9, the block at its east end 9.3, the lantern 26.1, the five roof lights 11, the roof terrace 5.7, the porch 6.2.
Scaled from photographs taken straight on: the underside of the lantern (6.7) and of the porch (4.5), the thin posts.
OpenStreetMap (way 365594349) has the hall right, but the lantern is up to 1.5 m off and the porch 1.4 m short.
On the east the hall touches Kiah Hall, the old white-columned railway office, which is a separate building, not drawn.
Left out: windows, louvres, the ruined edge of the brick wall, plant on the roof, the porch steps (they go below the street).
Seen: all sides but the east, which is hidden by Kiah Hall.

`along` runs east with Turner Boulevard (bearing 107.3), `out` runs south, to the courtyard.
"""


def draw(h):
    s = h.site(107.3, 32.077619, -81.099501)
    part, box, ring = h.part, s.box, s.ring
    p = [
        # The hall, with the roof terrace cut into it over the way to the courtyard.
        part(ring([(-73, -11), (74.4, -11), (74.4, 8), (-28.1, 8), (-28.1, .3), (-34.4, .3), (-34.4, 8), (-73, 8)]), 0, 9.6),
        part(box(-34.4, -28.1, .3, 13.3), 0, 5.7),
        part(box(-73, -34.4, 8, 13.3), 0, 5.9),
        part(box(-28.1, 60.7, 8, 13.3), 0, 5.9),
        part(box(60.7, 74.4, 8, 12.8), 0, 9.3),
        # The lantern: over the pavement it hangs clear of the ground on three thin posts.
        part(box(-36, -27, -13, -11), 6.7, 26.1),
        part(box(-36, -27, -11, -3.2), 9.6, 26.1),
        # The porch.
        part(box(-35.3, -27.2, 13.3, 18.6), 4.5, 6.2),
    ]
    for a in (-35.85, -31.5, -27.15):
        p.append(part(box(a - .15, a + .15, -13, -12.7), 0, 6.7))
    for a in (-35.3, -31.65, -28):
        p.append(part(box(a, a + .8, 17.8, 18.6), 0, 4.5))
    for a in (-35.3, -28):
        p.append(part(box(a, a + .8, 13.3, 14.1), 0, 4.5))
    for a0, a1 in ((-12.2, -8.6), (1.3, 4.9), (19.1, 22.7), (30.1, 33.7), (51.1, 54.7)):
        p.append(part(box(a0, a1, -5, 1.6), 9.6, 11))
    outline = ring([(-73, -11), (-36, -11), (-36, -13), (-27, -13), (-27, -11), (74.4, -11), (74.4, 12.8), (60.7, 12.8),
                    (60.7, 13.3), (-27.2, 13.3), (-27.2, 18.6), (-35.3, 18.6), (-35.3, 13.3), (-73, 13.3)])
    # The street side: the lantern over the long wall, the door under it.
    mark = ['...###.....',
            '...#.#.....',
            '...#.#.....',
            '...#.#.....',
            '...###.....',
            '...#.#.....',
            '###########',
            '###########',
            '###.#.#####',
            '###.#.#####']
    return {'o': [outline], 'p': p, 'v': 155, 'g': mark}
