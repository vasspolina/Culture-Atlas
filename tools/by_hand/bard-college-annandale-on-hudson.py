"""Bard College, Annandale-on-Hudson: the Center for Curatorial Studies and Hessel Museum of Art, 33 Garden Road
(CCS building by James Goettsch and Nada Andric, 1991-92; Hessel Museum wing by Goettsch Partners, opened 12 November
2006; Keith Haring Wing of the Library and Archives by HWKN Architecture, opened October 2025).

The record is a whole college of about 1,260 acres. By the organisation rule it is drawn as the one building through
which it is in the atlas: its art museum, CCS Bard with the Hessel Museum, whose opening hours and single-level plan the
record gives. The Fisher Center (Gehry) stands about 1.2 km to the north and is not drawn. The record's pin is a
point on OpenStreetMap's campus polygon (way 316442756), next to Hopson Cottage; the museum stands about 380 m to the
south-west, at 42.02025, -73.91411.

Sources: OpenStreetMap way 307321462 "Center For Curatorial Studies and Hessel Museum of Art" (one outline, no
heights), which matches the Esri World Imagery aerial to about 1 m and is kept as the outline. The aerial (taken while
the Haring Wing was being built) and an older Google aerial show the plan: a cross of flat-roofed wings around a
north-south spine; two white barrel-vaulted galleries and a flat white block to the north; the Hessel wing to the south,
with four clerestory strips on its central block; a small drum at the east wing's south-east corner. Photographs seen:
Wikimedia Commons "Bard College - IMG 8005" (from the south-east lawn: the Hessel wing's banded terracotta walls and
sawtooth clerestories, a vaulted gallery behind) and "Exterior of Bard College CCS Library & Archives" (a curved banded
wall); HWKN's five interior photographs of the Haring Wing (one tall storey under exposed steel trusses).
Published: the Hessel wing is 17,000 sq ft (Bard) or 20,000 sf (Goettsch), with two 20 by 40 ft galleries 18 ft high
lit by four long north-facing clerestories; the 1991 building is 38,000 sq ft; the Haring Wing is a one-storey masonry
addition, 6,000 sq ft (Bard, 2024) or 12,000 sq ft (Bard and HWKN, 2025). Estimated: every height (wings about 5 m,
the Hessel central block 7 m with clerestories to 9 m, vaults to 8 m), and the Haring Wing's footprint, which is not in
OpenStreetMap: it is drawn on the fenced slab and excavation east of the north block in the construction aerial,
about 15 by 36 m.

Frame: h.site(347) at the west end of the west wing (42.0203614, -73.9146772, the outline's first corner): `along`
runs north-north-west with the spine, `out` runs east-north-east, in metres.
"""

LAT, LON = 42.0203614, -73.9146772

# (a0, a1, o0, o1) boxes in the frame, base, top, roof, shape; positions from the mapped outline's corners.
BOXES = [
    ((-15.1, 0.0, 0.0, 38.0), 0, 5.0, 0, ''),          # west wing (1991), flat
    ((-15.6, -0.5, 44.0, 76.4), 0, 5.0, 0, ''),        # east wing (1991), flat
    ((-15.6, 31.0, 38.0, 44.0), 0, 5.5, 0, ''),        # north-south spine
    ((0.0, 31.0, 20.0, 38.0), 0, 8.0, 3.0, 'round'),   # west barrel-vaulted gallery
    ((0.0, 30.3, 44.0, 57.5), 0, 8.0, 3.0, 'round'),   # middle barrel-vaulted gallery
    ((-0.5, 36.3, 57.5, 77.9), 0, 6.5, 0, ''),         # north block, flat white roof
    ((30.3, 36.3, 57.5, 66.0), 6.5, 7.5, 0, ''),       # its north box on the roof
    ((-2.0, 34.0, 77.9, 92.5), 0, 6.0, 0, ''),         # Keith Haring Wing (2025), footprint estimated
    ((-32.0, -15.1, 29.4, 49.4), 0, 5.5, 0, ''),       # link from the wings to the Hessel wing, entrance
    ((-64.4, -26.0, 19.3, 28.5), 0, 5.5, 0, ''),       # Hessel wing, west bay
    ((-64.4, -36.8, 50.5, 59.1), 0, 5.5, 0, ''),       # Hessel wing, east bay
    ((-67.0, -29.0, 28.5, 50.5), 0, 7.0, 0, ''),       # Hessel wing, central gallery block
]
# The four clerestories on the central block, drawn as two steps each, rising to the north (glass faces north).
CLERESTORIES = [-55.0, -50.6, -45.6, -40.9]


def draw(h):
    s = h.site(347, LAT, LON)
    part = h.part
    p = [part(s.box(*b), base, top, roof, shape) for b, base, top, roof, shape in BOXES]
    for a in CLERESTORIES:
        p.append(part(s.box(a - 1.6, a + 1.6, 32.0, 48.5), 7.0, 8.0))
        p.append(part(s.box(a + 0.0, a + 1.6, 32.0, 48.5), 8.0, 9.0))
    p.append(part(s.circle(-14.5, 72.4, 3.6, 24), 0, 6.0))   # drum at the east wing's south-east corner
    ring = [s.at(a, o) for a, o in [
        (0.0, 0.0), (-0.3, 19.6), (31.0, 20.1), (30.3, 58.0), (36.4, 57.7), (36.3, 77.9), (-7.7, 76.4),
        (-7.6, 70.6), (-10.6, 70.5), (-10.7, 73.5), (-11.7, 75.0), (-13.9, 75.9), (-16.1, 76.1), (-18.5, 74.5),
        (-19.0, 71.0), (-17.8, 69.1), (-15.6, 67.9), (-15.5, 63.6), (-15.1, 43.1), (-18.3, 43.0), (-18.3, 48.0),
        (-29.6, 47.8), (-29.6, 49.4), (-32.0, 49.4), (-32.0, 57.9), (-36.8, 57.9), (-36.8, 59.2), (-59.4, 59.1),
        (-59.4, 57.6), (-64.4, 57.5), (-64.4, 48.9), (-67.0, 48.9), (-67.0, 29.0), (-64.7, 29.0), (-64.7, 20.5),
        (-58.7, 20.5), (-58.7, 19.3), (-37.3, 19.4), (-37.3, 20.5), (-26.0, 20.5), (-26.0, 29.3), (-15.1, 29.4),
        (-15.1, 9.2), (-10.7, 9.2), (-10.6, 1.7), (-4.1, 1.8), (-4.1, -0.1)]]
    o = [ring + [ring[0]], s.box(-2.0, 34.0, 77.9, 92.5)]
    # Its mark: the Hessel wing's low banded walls under four sawtooth clerestories, as from the south-east lawn.
    mark = ['...........',
            '.#.#.#.#...',
            '.##.##.###.',
            '.#########.',
            '###########',
            '###########']
    # From the south-east lawn, looking north-west at the Hessel wing with the vaulted galleries behind.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
