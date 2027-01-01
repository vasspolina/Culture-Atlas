"""Defence Services Museum, Naypyidaw (opened March 2012; built for the Tatmadaw, architect not published).

The museum is a campus, not one building: on a 603 acre site in Zeyathiri Township stand nine square exhibition
halls with low pyramidal roofs, two long halls with a front annex, an entrance building ("Building A") and four
small corner pavilions, all tied together by open, roofed walkways, set in a U round a large circular fountain.
The visitor comes down an avenue from the north, past the fountain, to Building A; the halls run up both sides and
two rows of halls stand behind Building A to the south.

Sources: Esri World Imagery (zoom 18) for every position and plan size; OpenStreetMap ways 212381161 to 212382283
(the halls as boxes, which agree with the imagery to a few metres); RECOIL's visit (single-storey halls with high
ceilings, open marble-floored corridors from the main hall to the service halls, the fountain in front of the
entrance, with a photograph taken from Building A over the fountain); the Avery Review (nine massive pavilions round
a fountain); visitors' photographs: a square hall from its side, the entrance building from across the fountain road, a
corner pavilion with its walkway from the air, and the inside of a walkway. They show one storey of tall windows under a
flat white roof with a deep edge, and a low green metal roof rising from that flat roof. Heights are read from those
photographs against the measured widths: flat roofs 12.5 m (pavilions 11.5 m), a hall's apex about 21 m, the other roofs
at the same pitch, walkways about 10 m (their piers stand so close that they are drawn as one solid strip). The porch of
Building A is open and stands on square piers; their number along the front is partly hidden in the photograph.
Plan sizes are measured: halls 72 m square outside, 60 m under the pyramid; Building A about 99 by 38 m with a
36 by 25 m porch to the north; long halls 35 by 74 m; corner pavilions about 44 m square.

Frame: origin at the centre of the fountain (19.892027, 96.259758). The whole layout is turned 1.2 degrees from
the compass, so `along` runs at bearing 88.8 (east, a little north), and `out` runs south, toward Building A and
the southern halls. The axis of symmetry lies at along = -1 to -2.5.
"""


def draw(h):
    s = h.site(88.8, 19.892027, 96.259758)
    P = h.part
    parts, outline = [], []

    def box(a, o, w, d):
        """A rectangle centred on (along a, out o), w along by d out."""
        return s.box(a - w / 2, a + w / 2, o - d / 2, o + d / 2)

    def hall(a, o, outer, core, band, eave, apex, shape='pyramidal', core_d=None, outer_d=None):
        r = box(a, o, outer, outer_d or outer)
        outline.append(r)
        parts.append(P(r, 0, band))
        parts.append(P(box(a, o, core, core_d or core), 0, apex, apex - eave, shape))

    # the nine square exhibition halls: flat roof band round a pyramidal roof
    for a, o in [(-354.5, -19), (-354.5, 154),        # west side
                 (352.5, -19), (352.5, 154),          # east side
                 (-100.5, 434.5), (95.5, 434.5),      # first row behind Building A
                 (-101, 570), (-2.5, 570), (96, 570)]:  # back row
        hall(a, o, 72, 60, 12.5, 12.5, 21)

    # the two long halls facing the fountain, each with a lower annex on its inner side
    for side in (-1, 1):
        a = -1 + side * 282
        hall(a, 65.5, 35, 29, 12.5, 12.5, 16.6, 'hipped', core_d=68, outer_d=74)
        r = box(-1 + side * 250.5, 66, 23, 36)
        outline.append(r)
        parts.append(P(r, 0, 12.5))
        parts.append(P(box(-1 + side * 250.5, 66, 17, 30), 12.5, 14.9, 2.4, 'hipped'))

    # the four corner pavilions where the walkways turn
    for a, o in [(-300, -247), (300, -247), (-300, 306), (300, 306)]:
        hall(a, o, 44, 38, 11.5, 11.5, 16.9)

    # Building A, the entrance hall: a long hipped block with an open porch on piers toward the fountain
    hall(-1.5, 292, 99, 92, 12.5, 12.5, 16.9, 'hipped', core_d=31, outer_d=38)
    r = box(-2.5, 263.5, 36, 25)
    outline.append(r)
    parts.append(P(r, 11, 12.5))
    parts.append(P(box(-2.5, 263.5, 30, 18), 12.5, 15.0, 2.5, 'hipped'))
    for a, o in [(-16.5, 0), (-9.5, 0), (9.5, 0), (16.5, 0), (-16.5, 15.5), (16.5, 15.5)]:
        parts.append(P(box(-2.5 + a, 252.8 + o, 1.8, 1.8), 0, 11))

    # the open roofed walkways
    walks = [
        s.box(-304.5, -293.5, -225, 284),     # west walkway, north pavilion to south pavilion
        s.box(294.5, 305.5, -225, 284),       # east walkway
        s.box(-278, -51, 300, 310),           # south-west pavilion to Building A
        s.box(48, 278, 300, 310),             # Building A to south-east pavilion
        s.box(-70.5, -60.5, 311, 534),        # Building A south to the back row, west
        s.box(55.5, 65.5, 311, 534),          # the same, east
        s.box(-65, -38.5, 527, 537),          # links along the back row
        s.box(33.5, 60, 527, 537),
        s.box(-318.5, -304.5, -40, -30),      # west halls to the west walkway
        s.box(-318.5, -304.5, 133, 143),
        s.box(305.5, 316.5, -40, -30),        # east halls to the east walkway
        s.box(305.5, 316.5, 133, 143),
    ]
    for r in walks:
        outline.append(r)
        parts.append(P(r, 0, 10))

    return {
        'o': outline,
        'p': parts,
        'v': 180,   # from the fountain side, looking south at Building A with the halls on either hand
        'g': [
            '#.........#',
            '#..#####..#',
            '##.#...#.##',
            '##.#...#.##',
            '.##.....##.',
            '##.#...#.##',
            '##.#...#.##',
            '#..#####..#',
            '###########',
            '..##.#.##..',
            '..##.#.##..',
        ],
    }
