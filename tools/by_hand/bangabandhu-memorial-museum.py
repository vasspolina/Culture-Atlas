"""Bangabandhu Memorial Museum, Dhaka: the ruins at Road 32 (new Road 11), Dhanmondi, as they stand in 2026.

The museum was Sheikh Mujibur Rahman's house (built 1960-66, two storeys, later a third), a museum from 1994, with a
six-storey extension of 2011 (library on its fifth floor, auditorium, galleries) on the plot to the east. Both were set
on fire on 5 August 2024; on 5-6 February 2025 a crowd with an excavator and a crane tore down more than half of the
house and the upper floors of the extension, and scrap collectors took much of the rest. Further attacks followed in
November and December 2025. Reports from August 2026 still describe a demolished house behind police barricades; no
clearing or rebuilding has been reported. This file draws the ruins, not the museum as it was.

Sources: Esri World Imagery, a WorldView-3 frame of 5 February 2026 at 0.31 m (the plan of what stands: a stepped
grey slab over the west half of the house plot with rubble east and south of it, and the cut-down extension east of an
empty gap); Wikimedia Commons photographs from the road, 19 June 2025 ("Destroyed Dhanmondi 32 in June 2025": the
house as a gutted three-storey concrete and brick frame, the extension as a burnt two-storey brick block with
cantilevered slabs and a brick core on its roof) and 21 March 2026 ("Dhanmondi 32 House": the same frame, overgrown);
OpenStreetMap way 506424994 (the house plot, 16 by 27 m) and ways 506424998 (the extension block), 1447314969 (a
link block between them, now gone: trees and rubble on the imagery) and 1427414025 (a small block behind the house);
The Daily Star (7 Feb 2025: "only a three-storey skeleton"), Prothom Alo and Wikipedia for the events.
Published: the storey counts before the attacks (house three, extension six). Estimated: everything that stands now,
from the imagery and the two photographs: the house frame 10.5 m (three storeys) over its western strip, 7 m (two
storeys) for the lower slabs to its east and north-east; the extension 7.5 m (two storeys left) with a 10 m roof core;
the back block 3.5 m. Imagery positions are shifted 1-3 m south-east to allow for roof lean and to meet the mapped
outlines.

Frame: origin at the record's pin, on the house plot; `along` runs 76 degrees (east-north-east), with Road 32 and the
lake shore in front; `out` runs to its right, south-south-east, towards the road (out < 0 is the back of the plot).
The house faced the road and the lake to the south, so the camera looks north-north-west.
"""


def draw(h):
    s = h.site(76)
    P = h.part

    def q(pts, da=1.0, do=2.0):
        return s.ring([(a + da, o + do) for a, o in pts])

    # the original house, what stands of its frame: a three-storey strip on the west, lower slabs east of it
    main = q([(-7.6, -13.1), (3.1, -13.2), (2.7, -6.0), (-1.8, -6.0), (-2.6, 6.2), (-6.8, 6.3)])
    ne = q([(3.1, -13.2), (7.1, -13.3), (6.6, -5.9), (2.7, -6.0)])
    step = q([(-1.8, -6.0), (2.7, -6.0), (1.4, 6.1), (-2.6, 6.2)])
    # the small block behind the house, as OpenStreetMap maps it
    back = [[90.37643, 23.7518491], [90.3763702, 23.751833], [90.3763532, 23.751886], [90.376413, 23.7519021],
            [90.37643, 23.7518491]]
    # the extension, cut down to two storeys, as OpenStreetMap maps its block; its roof core from the imagery
    ext = [[90.3766728, 23.7518238], [90.3768311, 23.751857], [90.376869, 23.7517054], [90.3767107, 23.7516723],
           [90.3766728, 23.7518238]]
    core = q([(28.1, -9.5), (31.4, -9.3), (29.8, -2.6), (26.8, -3.1)], 2.3, 2.9)

    parts = [
        P(main, 0, 10.5),
        P(ne, 0, 7),
        P(step, 0, 7),
        P(back, 0, 3.5),
        P(ext, 0, 7.5),
        P(core, 7.5, 10),
    ]
    o = [main, ne, step, back, ext]
    g = [
        '...........',
        '.#####.....',
        '.#.#.#.....',
        '.#####.....',
        '.#...#.....',
        '.##.##.....',
        '.#...#.####',
        '.#####.####',
        '.#.#.##.#.#',
        '###########',
        '...........',
    ]
    return {'o': o, 'p': parts, 'v': 346, 'g': g}
