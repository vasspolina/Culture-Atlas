"""Dia Beacon, Riggio Galleries, 3 Beekman Street, Beacon (Nabisco box-printing plant, 1929; converted for Dia by
Robert Irwin with OpenOffice, opened 2003).

The record's pin stands on a house on the far side of Beekman Street; the museum is the building OpenStreetMap names
Dia:Beacon (way 116359811), about 190 m to the west-southwest, and its outline matches the aerial view (Esri World
Imagery), so the footprint is that outline. From the aerial view: a long brick block on the building's north-south
axis, the northern 86 m roofed with about sixteen rows of north-facing sawtooth skylights, crossed by two service
strips; the southern 62 m flat-roofed in several levels with east-west monitors and taller blocks along its west side;
a 14 m wide wing along the west edge of the southern part; the cafe and bookshop block projecting north at the
northeast corner; the small entrance porch on the north front, which faces the parking court and its orchard.
Photographs (Wikimedia Commons: the entrance front, "Dia Beacon (55195273088).jpg" and "Beacon dia entrance.JPG"; the
west side over the sunken courtyard, "Beacon dia cote.JPG"; the view from the south, "Diabeacon 2006.jpg") give the
proportions: the north front about two door-heights of brick, the porch lower than it, the skylights just showing over
the parapet, a dark-brick block rising well above the roofs in the southern part.
Published: the 1929 date, about 240,000 square feet of galleries and 34,000 square feet of skylights (Wikipedia).
Estimated: every height (north front 6.6 m, sawtooth rows 2.6 m high on a 5.3 m pitch, the southern roofs 8 m, the
tall block 15 m, from photographs and aerial shadows); the ground falls to the south, which the model does not show.
`along` runs east-northeast along the north front (bearing 80) from its west corner; `out` runs south-southeast, into
the building, from that front.
"""


def draw(h):
    s = h.site(80, 41.5006688, -73.9833207)
    part = h.part
    # The ground the building covers, as OpenStreetMap outlines it (way 116359811).
    osm = [(-73.9833207, 41.5006688), (-73.9827644, 41.5007454), (-73.9827745, 41.5007866), (-73.9828138, 41.5007812),
           (-73.9828224, 41.5008162), (-73.9827737, 41.5008229), (-73.982701, 41.5008329), (-73.982692, 41.5007963),
           (-73.982731, 41.500791), (-73.9827218, 41.5007534), (-73.9823906, 41.500799), (-73.982451, 41.5010453),
           (-73.9822264, 41.5010762), (-73.9820758, 41.5004603), (-73.9819753, 41.500052), (-73.9818428, 41.4995141),
           (-73.981959, 41.4994979), (-73.9831522, 41.4993313), (-73.983318, 41.4999665), (-73.9831541, 41.4999899),
           (-73.983172, 41.5000627), (-73.9832402, 41.500341)]
    o = [[lon, lat] for lon, lat in osm]
    porch = [s.of(p) for p in osm[1:10]]
    p = []
    # The north galleries: the brick box under the sawtooth roof.
    deck = 6.0
    p.append(part(s.ring([(0, 0), (47.2, -0.3), (50.8, -0.6), (78.9, -0.8), (97.9, -0.8), (98.6, 86), (0.4, 86)]), 0, 6.6))
    # Sixteen rows of sawtooth skylights, each a long east-west ridge, set inside the parapet.
    pitch = 5.3
    for i in range(16):
        o0 = 1.0 + i * pitch
        p.append(part(s.box(1.0, 97.4, o0, o0 + pitch), deck, deck + 2.6, 2.6, 'gabled'))
    # The two service strips that cross the rows from north to south.
    for a0 in (25.0, 68.0):
        p.append(part(s.box(a0, a0 + 6.0, 0.8, 85.2), deck, 7.4))
    # The entrance porch on the north front, lower than the wall.
    p.append(part(s.ring(porch), 0, 5.4))
    # The cafe and bookshop block at the northeast corner.
    p.append(part(s.ring([(78.9, -0.8), (78.7, -28.7), (97.7, -28.8), (97.9, -0.8)]), 0, 5.6))
    # The south part: flat roofs at a higher level, the ground falling away to the south.
    p.append(part(s.ring([(0.4, 86), (98.6, 86), (99.0, 148.0), (0.0, 148.6)]), 0, 8.0))
    # Its east-west roof monitors.
    for o0, a0, a1 in ((92, 30, 95), (104, 20, 95), (116, 18, 95), (128, 18, 95), (140, 18, 80)):
        p.append(part(s.box(a0, a1, o0, o0 + 4.5), 8.0, 9.6))
    # The wing along the west edge of the south part.
    p.append(part(s.ring([(-13.4, 77.0), (0.6, 76.8), (0.4, 148.6), (-12.0, 149.1)]), 0, 9.0))
    # The taller blocks on the west side of the south part: a stair tower, a long block and the dark brick block.
    p.append(part(s.box(1.5, 6.5, 81, 90), 0, 12.0))
    p.append(part(s.box(7.0, 12.5, 83, 114), 0, 11.0))
    p.append(part(s.box(1.5, 13.0, 114, 134), 0, 15.0))
    # Its mark on the map: the entrance front, the skylights over the parapet, the porch and its door.
    mark = ['.#.#.#.#.#.',
            '###########',
            '###########',
            '##.#####.##',
            '##.#####.##',
            '##.##.##.##',
            '##.##.##.##',
            '#####.#####']
    # Seen from the parking court: the camera looks south-southeast at the north front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 170, 'g': mark}
