"""Museum de Fundatie, Blijmarkt 20, Zwolle: the former Paleis van Justitie (1838-1841), with De Wolk, the cloud-shaped
extension on its roof by Bierman Henket architecten (opened 2013), clad in some 55,000 ceramic tiles by Royal Tichelaar.

Sources: OpenStreetMap's footprint of the palace (way 271001673, BAG, start date 1838), which is right and is the
outline; Bierman Henket's published drawings on ArchDaily (Blijmarkt facade, two cross sections, the fourth-floor plan
with the cloud over the roof) and photographs from the Blijmarkt and from the Koestraat by Joep Jacobs and the architects.
Published: the plan (main block 38 x 25 m, a portico risalit 14.4 m wide on the Blijmarkt and a deeper one at the back,
from the BAG outline). Estimated by scaling the drawings to the 38 m front: cornice 11.0 m, attic 11.7 m, low hipped roof
to 12.6 m, pediment apex 13.5 m; the cloud an ellipsoid about 34 x 23 m in plan, from about 13.4 m to 25.8 m (the
sections give about 26 m), widest at about 19 m, its middle about 0.7 m behind the middle of the block, resting on a flat
raised roof deck. The back pediment follows the roof lines of the plan; no photograph of the back was seen.
`along` runs with the Blijmarkt front from its south-east end to its north-west end; `out` runs from the building
toward the Blijmarkt; the front wall is at out = 3.7, the portico risalit reaches out = 6.8.
"""
import math


def draw(h):
    s = h.site(302.5)
    part = h.part
    p = []
    # The palace: the main block, its attic and low hipped roof.
    p.append(part(s.box(-19.6, 18.5, -21.2, 3.7), 0, 11.7))
    p.append(part(s.box(-19.4, 18.3, -21.0, 3.5), 11.7, 12.6, 0.9, 'hipped'))
    # The portico risalit on the Blijmarkt and the pediment roof that runs back from it.
    p.append(part(s.box(-8.0, 6.4, 3.7, 6.8), 0, 11.0))
    p.append(part(s.box(-8.0, 6.4, -6.0, 6.8), 11.0, 13.5, 2.5, 'gabled'))
    # The risalit at the back, with its own pediment roof.
    p.append(part(s.box(-8.1, 6.4, -27.0, -21.2), 0, 11.0))
    p.append(part(s.box(-8.1, 6.4, -27.0, -12.0), 11.0, 13.2, 2.2, 'gabled'))
    # The low gate wall at the north-west end.
    p.append(part(s.box(18.5, 21.4, -2.1, -0.6), 0, 3.0))
    # The raised roof deck with its glazed band, on which the cloud rests.
    p.append(part(s.box(-14.5, 13.0, -19.0, 1.0), 11.7, 13.4))
    # De Wolk: an ellipsoid of 34 x 23 m, its lower half in slices, its upper half one dome.
    ca, co, ra, ro = -0.8, -9.4, 17.0, 11.5
    mid, low = 19.2, 7.0

    def ellipse(f, n=40):
        return s.ring([(ca + ra * f * math.cos(2 * math.pi * i / n), co + ro * f * math.sin(2 * math.pi * i / n)) for i in range(n)])

    zs = [13.4, 14.2, 15.0, 15.9, 16.8, 17.8, 19.2]
    for z0, z1 in zip(zs, zs[1:]):
        f = math.sqrt(max(0.0, 1 - ((mid - z1) / low) ** 2))
        p.append(part(ellipse(f), z0, z1))
    p.append(part(ellipse(1.0), mid, 25.8, 25.8 - mid, 'dome'))
    # The ground the palace covers, as OpenStreetMap (BAG) outlines it.
    o = s.ring([(-19.6, 3.7), (-19.6, -21.2), (-8.1, -21.2), (-8.1, -27.0), (6.4, -27.0), (6.4, -21.2), (18.4, -21.1),
                (18.5, -2.2), (21.4, -2.1), (21.4, -0.6), (18.5, -0.6), (18.5, 3.8), (6.4, 3.8), (6.4, 6.8), (-8.0, 6.8),
                (-8.0, 3.7)])
    # Its mark: the cloud over the pedimented portico.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '....###....',
            '.#.#####.#.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the Blijmarkt: the camera looks south-west at the portico, the cloud behind and above it.
    return {'o': [o], 'p': p, 'v': 212.5, 'g': mark}
