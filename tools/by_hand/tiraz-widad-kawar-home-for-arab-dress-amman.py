"""Tiraz: Widad Kawar Home for Arab Dress, Amman: a modern stone house on a street corner, its two-storey block set at
the corner with a rough stone tower at one end, an oversailing roof and a deep balcony over the porch, and one-storey
wings to the west and north.

Sources: OpenStreetMap way 656437904 (outline), the Esri satellite view (roof divisions, balcony, terrace), and the
centre's own photograph from the corner gate (tirazcentre.org). No plan or published height was found.
Measured from the outline and the satellite view: plan sizes. Estimated: every height, from the storeys and steps in
the photograph (terrace 1.2 m, balcony parapet 5.4 m, roof 8.3 m). The wings' single storey is read from the photograph
(north) and from the shadows (west); their backs are not seen in any photograph.
`along` runs north-east with the entrance side, `out` runs south-east, both from the house's east corner.
"""


def draw(h):
    s = h.site(56, h.pin[0] - 0.7 / 111320, h.pin[1] + 2.4 / 94450)
    p = [
        h.part(s.box(-21.5, -8.1, -11.6, -0.4), 0, 5.2),          # west wing
        h.part(s.ring([(-10.0, -15.9), (4.2, -15.9), (4.0, -7.2), (-8.1, -7.2), (-8.1, -11.6), (-10.0, -11.6)]), 0, 5.2),   # north wing
        h.part(s.box(-8.1, 3.0, -7.5, 1.4), 0, 1.2),              # terrace under the block and the porch
        h.part(s.box(-8.1, -0.8, -7.5, -0.3), 1.2, 7.3),          # two-storey block
        h.part(s.box(-9.4, -7.2, -4.6, 0.1), 0, 8.0),             # rough stone tower
        h.part(s.ring([(-7.2, -7.7), (0.6, -7.7), (2.2, -0.1), (-7.2, -0.1)]), 7.3, 8.3),   # oversailing roof, a prow at the corner
        h.part(s.box(-3.4, 2.8, -7.5, 0.2), 4.3, 5.4),            # balcony over the porch
        h.part(s.box(2.2, 2.7, -0.4, 0.1), 1.2, 4.3),             # its post
        h.part(s.box(-5.0, -3.2, 1.4, 2.0), 0, 0.8),              # steps
        h.part(s.box(-5.0, -3.2, 2.0, 2.6), 0, 0.4),
    ]
    o = s.ring([(-21.5, -11.6), (-10.0, -11.6), (-10.0, -15.9), (4.2, -15.9), (4.0, -7.2), (3.0, -7.2), (3.0, 1.4), (-8.1, 1.4), (-8.1, -0.4), (-21.5, -0.4)])
    return {'o': [o], 'p': p, 'v': 290, 'g': [
        '........##.',
        '.#########.',
        '.######..#.',
        '.#..###..#.',
        '.#..#######',
        '.##########',
        '.#..##...#.',
        '.#..##...#.',
        '###########',
    ]}
