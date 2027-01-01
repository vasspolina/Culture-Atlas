"""Southern Academy for the Performing Arts (SAPA), Rienzi Kirton Highway, San Fernando (opened 2012).

From photographs on the academy's own pages (facebook.com/sapattinfo) and an aerial press photograph
(Trinidad Express): a glazed horseshoe drum round the auditorium, three tall glazed tiers on an open ground
floor, with a curved glass-roofed wing sweeping round its back from a low western end to a wedge that runs
down to the fountain pool on the east. No outline is mapped in OpenStreetMap; the plan is measured on the
Esri aerial view (zoom 18, which can lie several metres off): drum 50 m across, the wing an arc of 63 m
radius and about 8 m deep, 150 m from tip to tip. No height is published: the drum is put at about 19 m by
its four levels, and the wing is judged against it in the aerial photograph (about half the drum's height
at the west, falling from near the drum's height to one storey at the eastern tip).
The frame stands on the building, about 110 m west of the record's pin, which is in the car park.
`along` runs east with the highway, `out` runs south towards it.
"""


def draw(h):
    s = h.site(90, 10.267472, -61.465255)
    part = h.part
    p = []
    # The horseshoe drum, its straight sides and the stage behind.
    p.append(part(s.circle(-18, 2, 25, 48), 0, 19))
    p.append(part(s.box(-43, 7, -22, 2), 0, 19))
    p.append(part(s.box(-27, 1, -31, -20), 0, 19))
    # The curved wing round the back, in steps: low at the west, highest beside the drum, down to the pool.
    for a0, a1, top in ((-147.5, -98, 9), (-98, -62, 13), (-62, -46, 16), (-46, -32, 13), (-32, -19, 10), (-19, -8, 6)):
        p.append(part(s.arc(-22, 31, 55, 63, a0, a1, 12), 0, top))
    mark = ['...........',
            '...#####...',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#..##']
    o = s.arc(-22, 31, 24, 63, -147.5, -8, 36)
    # Seen from the highway side: the camera looks north-north-west.
    return {'o': [o, s.circle(-18, 2, 25, 48)], 'p': p, 'v': 335, 'g': mark}
