"""Zotov Centre for Constructivism, in the main building of the former Bread Factory No. 5 (Khlebozavod imeni Zotova),
Khodynskaya ulitsa 2 building 1, Krasnaya Presnya, Moscow. Built 1929 to 1933 around G. P. Marsakov's ring conveyor
(the architecture is attributed to A. S. Nikolsky's workshop); listed in 2004, restored by VTB's developer beside the
Presnya City towers, and opened as the Zotov Centre in 2022 in the main building, which the centre holds.

The building is a brick drum (the round bakery hall, its shape set by the ring conveyor) with glazed bays all round, a
small round drum on the middle of its flat roof, a three-storey red-brick wing running south-east to the roundabout of
Khodynskaya ulitsa and Presnensky Val, a tall thin sign slab ("KHLEBOZAVOD", the "5" at its top) standing where the
wing meets the drum, and a small block on the drum's north-west side. Sources: the Russian Wikipedia article (shape,
the three-level wing, dates), the photograph from the roundabout on Wikimedia Commons ("Presnya City and Hlebozavod
No. 5 1.jpg"), Esri satellite imagery (the plan: drum, middle drum, wing, slab, north-west block) and OpenStreetMap
(relation 3369087, 7 levels; the roof drum mapped as building:part at level 6 to 7).

Published: none of the dimensions. From the OpenStreetMap outline, which matches the aerial view and is used as `o`:
the drum about 35 m across, the wing about 12 m wide and 32 m long beyond the drum, the roof drum about 5 m across.
Estimated from the photograph: the drum 24 m (six storeys), the roof drum 28 m, the wing 13 m with a raised front
parapet ("1931") to 15.5 m, the sign slab 29 m, the north-west block 12 m.

`along` runs south-east (bearing 148.5) down the wing's axis from the drum's centre to the roundabout; `out` runs
south-west, to its right. The record's pin (55.626, 37.606) is about 16 km away in the south of Moscow; the building
stands at 55.7703, 37.5647.
"""

OUTLINE = [
    [37.564816, 55.770077], [37.564998, 55.769911], [37.565168, 55.769973], [37.564966, 55.770133],
    [37.5649, 55.770184], [37.564872, 55.770207], [37.564901, 55.770232], [37.564922, 55.770261],
    [37.564932, 55.770291], [37.564932, 55.770321], [37.564922, 55.770351], [37.564902, 55.770379],
    [37.564872, 55.770404], [37.564835, 55.770426], [37.564791, 55.770444], [37.564741, 55.770456],
    [37.564689, 55.770463], [37.564635, 55.770464], [37.564582, 55.770459], [37.564531, 55.770449],
    [37.564484, 55.770433], [37.564444, 55.770413], [37.564396, 55.770437], [37.564373, 55.770422],
    [37.564354, 55.770406], [37.564325, 55.770372], [37.564309, 55.770336], [37.564371, 55.770331],
    [37.564368, 55.770299], [37.564377, 55.770267], [37.564382, 55.770256], [37.564394, 55.770239],
    [37.564421, 55.770213], [37.564458, 55.77019], [37.564505, 55.77017], [37.564551, 55.770158],
    [37.564607, 55.770149], [37.564674, 55.770148], [37.564731, 55.770154], [37.564758, 55.770129],
    [37.564787, 55.770103], [37.564816, 55.770077]]


def draw(h):
    s = h.site(148.5, 55.770306, 37.564649)
    part = h.part
    p = []
    # The round bakery hall and the drum on its roof.
    p.append(part(s.circle(0, 0, 17.5, 48), 0, 24))
    p.append(part(s.circle(-0.5, 0.5, 2.5, 16), 24, 28))
    # The red-brick wing to the roundabout, from inside the drum's edge.
    p.append(part(s.ring([(12, -5.8), (26.8, -6.8), (48.5, -8.4), (48.9, 4.4), (12, 4.5)]), 0, 13))
    # The raised parapet at its front end, with the date.
    p.append(part(s.box(45.0, 48.6, -5.5, 1.5), 13, 15.5))
    # The sign slab where the wing meets the drum.
    p.append(part(s.box(16.8, 20.0, -6.2, 4.4), 0, 29))
    # The small block on the drum's north-west side.
    p.append(part(s.ring([(-15.5, 4.2), (-20.7, 5.8), (-20.0, 8.0), (-19.1, 9.9), (-16.9, 13.4), (-14.0, 16.4),
                          (-12.0, 14.0)]), 0, 12))
    g = [
        '....###....',
        '....#.#....',
        '....###....',
        '....#.#....',
        '.####.####.',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#######',
        '#.#.##.#.##',
        '#.#.#######',
        '###########',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 328.5, 'g': g}
