"""Hong Kong Palace Museum, 8 Museum Drive, West Kowloon Cultural District (Rocco Design Architects Associates, Rocco
Yim; built 2019-2022, opened 3 July 2022).

A square bronze vessel (a ding): a box clad in bronze-coloured horizontal bands, wider at the top than at the foot, its
walls leaning out as they rise. Glazed slots cut into it are the atria. The west slot (towards Lantau) and the east
slot (towards the entrance plaza) run up through the roofline. The south atrium (towards Hong Kong Island) is a glazed
recess under a full-width top band. A dark glazed storey sits set back on the roof, and the ground floor is a recessed
glazed band.
Sources: OpenStreetMap, which maps the block (ways 791245504 and 1518633716, together 77 by 66 m, with the west and
east slots cut out) under the museum's site outline (way 640750810, building=no). Esri World Imagery, which shows the
same roof with both slots, the roof storey and the plant inside it. Wikimedia Commons photographs: "Hong Kong, Part 9
- HongKong8553.jpg" (from the harbour to the southwest, the west and south faces), "香港故宮文化博物館（2022）.jpg" and
"香港故官文化博物館-1.jpg" (from the West Kowloon roads, a long face with its two slots and the roof storey), "Hong Kong
Palace Museum 13-12-2026.jpg" (from the entrance road to the east), "Hong Kong Palace Museum 2022.jpg" (a corner from
the park) and "Hong Kong Palace Museum Model 201706.jpg" (the architect's model: the top band over the recessed atrium
and the leaning corner blocks). Also the museum's page on the building and the 2017 WKCD task-force paper.
Published: seven storeys and a basement, about 30,000 m2 of floor and a 13,000 m2 site, and a building height of
50 mPD. Ground at the harbour promenade is about 6 mPD, so the top is about 44 m up. Estimated from the photographs:
the bronze box at 38 m and the roof storey 6 m above it; the lean of the walls (about 4 m over the height, drawn as
stepped bands); the ground floor's glazed band, 5 m high and set back 6 m; the south recess (about 21 m wide, 6 m
deep, up to 28.5 m); where the roof storey stands on the roof.
The plan and both slots are OpenStreetMap's. The footprint matches the imagery once the lean of the photograph is
allowed for.
`along` runs east along the north face, from the west (harbour) face (0) to the east face (77.4). `out` runs south
from the north face (0) to the south face (66.4). The frame's origin is the block's northwest corner.
"""


def draw(h):
    s = h.site(89.7, 22.3018561, 114.1547011)
    part = h.part
    A, O = 77.4, 66.4                       # the bronze box at its widest, the top band
    wn = (11.5, 22.7, 41.7)                 # the west slot: depth from the west face, and its sides (out)
    en = (69.9, 22.4, 43.1)                 # the east slot: where it starts (along), and its sides (out)
    sr = (29.0, 50.0, O - 6.0)              # the south atrium recess: along from, to, and its back wall (out)
    p = []

    def layer(z0, z1, d, recess):
        """One band of the box, set in by d on every face, with the two slots cut out and, low down, the south recess."""
        boxes = [(d, wn[0], d, wn[1]), (d, wn[0], wn[2], O - d),          # beside the west slot
                 (en[0], A - d, d, en[1]), (en[0], A - d, en[2], O - d)]  # beside the east slot
        if recess:
            boxes += [(wn[0], sr[0], d, O - d), (sr[0], sr[1], d, sr[2]), (sr[1], en[0], d, O - d)]
        else:
            boxes += [(wn[0], en[0], d, O - d)]
        for a0, a1, o0, o1 in boxes:
            p.append(part(s.box(a0, a1, o0, o1), z0, z1))

    # The ground floor: a glazed band set back under the bronze.
    layer(0.0, 5.0, 6.0, True)
    # The bronze walls, leaning out as they rise: four bands, each a little wider than the one below. The south atrium
    # is a glazed recess up to 28.5 m, and the top band runs over it.
    bands = [(5.0, 13.0, 4.0), (13.0, 21.0, 2.7), (21.0, 28.5, 1.4), (28.5, 38.0, 0.0)]
    for z0, z1, d in bands:
        layer(z0, z1, d, z1 <= 28.5)
    # The dark glazed storey set back on the roof, to the 50 mPD height (about 44 m above the promenade).
    p.append(part(s.box(12.0, 65.0, 2.0, 61.0), 38.0, 44.0))
    # The ground the building covers: OpenStreetMap's block with its two slots.
    o = s.ring([(0, 0), (A, 0), (A, en[1]), (en[0], en[1]), (en[0], en[2]), (A, en[2]), (A, O), (0, O),
                (0, wn[2]), (wn[0], wn[2]), (wn[0], wn[1]), (0, wn[1])])
    # Its mark: the vessel from the harbour. The roof storey, the full top band, the leaning corner blocks either side
    # of the glazed atrium, and the narrow glazed foot.
    mark = ['...#####...',
            '###########',
            '###########',
            '###########',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '..##...##..',
            '..##...##..',
            '...#####...']
    # Seen from the harbour to the southwest, as from Kennedy Town: the camera looks northeast at the west and south faces.
    return {'o': [o], 'p': p, 'v': 35, 'g': mark}
