"""Glenstone, the Pavilions, 12100 Glen Road, Potomac, Maryland (Thomas Phifer and Partners, opened 4 October 2018;
landscape by PWP Landscape Architecture).

The record stands for the museum, and its main building is the Pavilions: separate boxes of grey precast concrete
around a sunken Water Court. Glenstone's first gallery (Gwathmey Siegel, 2006) stands about 300 m to the south-east and
is not drawn here. From the meadow the Pavilions read as separate buildings. The single-storey concourse that links
them runs round the court under a planted meadow roof, so above ground only the boxes show. The court is cut down into
the hill, and its glass walls end at meadow level. The model therefore stands on the meadow: each box rises from it by
the height it shows outside. The concourse and the court are not drawn.

Sources: OpenStreetMap's relation 19573356 "Pavilions" (twelve building parts and the Water Court as a pond, no
heights), which matches the boxes on the Esri World Imagery aerial to about 1 m. The pavilions' outlines are taken
from it. One part, way 1324405109, joins two volumes that the aerial shows apart: the glass-roofed entrance box on the
east walk and the skylit gallery beside the court. They are split here. Photographs seen: Wikimedia Commons
"Glenstone-2018-10-11-exterior-1", "-12-exterior-2", "-21-exterior-3", "-22-exterior-4" (a panorama from the meadow
roof across the court), "Glenstone museum in May 2025 01" to "04", and "Glenstone 02" to "16". Published: the blocks
are 6 ft long and 1 ft high (Wikipedia, ArchDaily), the court's glass panels are 30 ft tall, the On Kawara room has an
11 m ceiling under a square skylight (Azure), and the volumes rise to 60 ft at most from their lowest floor (Galerie).
Estimated: every height above the meadow. Counting 1 ft courses in the photographs gives 5 to 6 m for the boxes shot
whole. The aerial's morning shadows, scaled to those boxes, give relative heights, and they show the south-west room
as an open-topped walled court with a sculpture inside. Which box is the Kawara room is not established. The small
skylit box on the court's north side is drawn tallest, as a tall narrow box behind the court is in the panorama.

Frame: h.site(0) at 39.0582, -77.2514, the middle of the group: `along` runs north, `out` runs east, in metres.
"""

LAT, LON = 39.0582, -77.2514

# (south, north, west, east) in metres north and east of the frame's origin, from the OpenStreetMap parts; top in m.
BOXES = [
    ((0.2, 26.5, -16.1, 2.8), 6.5),      # north gallery, three skylit bays (way 1324405113)
    ((7.6, 17.2, -36.3, -23.0), 4.5),    # small north-west box (1324405114)
    ((4.9, 20.5, 23.6, 42.4), 6.0),      # north-middle box (1324405111)
    ((12.3, 28.4, 47.0, 57.1), 6.0),     # narrow north-east box, skylight strip (1324405110)
    ((-13.5, 7.2, 51.5, 63.6), 4.0),     # glass-roofed entrance box on the east walk (east half of 1324405109)
    ((-19.9, -6.6, 33.7, 49.6), 6.0),    # skylit gallery on the court's east side (west half of 1324405109)
    ((-7.8, 3.3, 9.0, 18.3), 8.5),       # small skylit box on the court's north side, drawn tallest (1324405112)
    ((-25.7, -6.7, -59.3, -22.9), 6.0),  # long west gallery (1324405115)
    ((-37.3, -26.2, 14.6, 24.8), 7.0),   # small skylit box on the court's south side (1324405117)
    ((-56.9, -35.2, -9.5, 11.2), 6.5),   # south-west gallery (1324405119)
    ((-85.4, -42.4, 23.7, 48.1), 7.0),   # long south gallery, six skylit bays (1324405118)
    ((-57.7, -46.2, 50.4, 59.1), 4.0),   # small south-east box (1324405116)
]
OPEN_COURT = (-68.9, -42.9, -36.2, -17.3)   # the open-topped walled room to the south-west (1324405120)
OPEN_TOP, WALL = 4.5, 0.9


def draw(h):
    s = h.site(0, LAT, LON)
    part = h.part
    p, o = [], []
    for (n0, n1, e0, e1), top in BOXES:
        ring = s.box(n0, n1, e0, e1)
        p.append(part(ring, 0, top))
        o.append(ring)
    # The open room: four walls, nothing over it.
    n0, n1, e0, e1 = OPEN_COURT
    w = WALL
    for box in ((n0, n0 + w, e0, e1), (n1 - w, n1, e0, e1), (n0 + w, n1 - w, e0, e0 + w), (n0 + w, n1 - w, e1 - w, e1)):
        p.append(part(s.box(*box), 0, OPEN_TOP))
    o.append(s.box(n0, n1, e0, e1))
    # Its mark: concrete boxes of several heights standing apart in the meadow, as in the panorama.
    mark = ['......#....',
            '......#....',
            '.##...#..##',
            '.##.###..##',
            '.##.###.###',
            '.##.###.###',
            '###########']
    # Seen from the south-west, looking north-east over the south and west galleries toward the court.
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
