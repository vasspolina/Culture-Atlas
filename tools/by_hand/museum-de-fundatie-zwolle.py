"""Museum de Fundatie, Blijmarkt 20, Zwolle: the former Paleis van Justitie (1838-1841), with De Wolk, the cloud-shaped
extension on its roof by Bierman Henket architecten (opened 2013), clad in some 55,000 ceramic tiles by Royal Tichelaar.

Sources: OpenStreetMap's footprint of the palace (way 271001673, BAG, start date 1838), which is right and is the
outline; Bierman Henket's published drawings on ArchDaily (Blijmarkt facade, two cross sections, the fourth-floor plan
with the cloud over the roof, the first-floor plan with the columns) and photographs of both fronts: the Blijmarkt (the
side with the cloud's window) and the park at the Potgietersingel (the side with the golden bird), and one from the air.
Published: the plan (main block 38 x 25 m, a portico 14.4 m wide on the Blijmarkt and a deeper one at the back,
from the BAG outline; six free-standing columns in each, 2.5 m apart, with one more behind each end at the back; the wall
set back 2.6 m behind the middle of the front portico and standing 2.2 m forward at the back). Estimated by scaling the drawings to the 38 m front: cornice 11.0 m, columns from 0.9 to 9.1 m, attic 11.7 m, low hipped roof
to 12.6 m, pediment apex 13.5 m; the cloud an ellipsoid about 34 x 23 m in plan, from about 13.4 m to 25.8 m (the
sections give about 26 m), widest at about 19 m, its middle about 0.7 m behind the middle of the block, resting on a flat
raised roof deck. The steps are read from the
photographs.
`along` runs with the Blijmarkt front from its south-east end to its north-west end; `out` runs from the building
toward the Blijmarkt; the front wall is at out = 3.7, the portico reaches out = 6.8.
"""
import math


def draw(h):
    s = h.site(302.5)
    part = h.part
    p = []
    # The palace: the main block, its wall set back behind the front portico; its attic and low hipped roof.
    p.append(part(s.ring([(-19.6, 3.7), (-19.6, -21.2), (18.5, -21.2), (18.5, 3.7), (3.1, 3.7), (3.1, 1.1), (-4.2, 1.1),
                          (-4.2, 3.7)]), 0, 9.1))
    p.append(part(s.box(-19.6, 18.5, -21.2, 3.7), 9.1, 11.7))
    p.append(part(s.box(-19.4, 18.3, -21.0, 3.5), 11.7, 12.6, 0.9, 'hipped'))
    # The portico on the Blijmarkt: steps, six columns, the beam, and the pediment roof that runs back from it.
    row = (-6.85, -4.35, -1.85, 0.65, 3.15, 5.65)
    for i, d in enumerate((1.0, 0.5, 0)):
        p.append(part(s.box(-8.2 - d, 6.6 + d, 1.1 if i == 2 else 3.7, 7.0 + d), 0.3 * i, 0.3 * (i + 1)))
    p += [part(s.circle(a, 6.2, 0.48, 14), 0.9, 9.1) for a in row]
    p.append(part(s.box(-8.0, 6.4, 3.7, 6.8), 9.1, 11.0))
    p.append(part(s.box(-8.0, 6.4, -9.0, 6.8), 11.0, 13.5, 2.5, 'gabled'))     # longer than wide, so the pediment faces the square
    # The portico at the back: a low terrace, six columns and one behind each end, the middle of the wall coming forward.
    p.append(part(s.box(-9.0, 7.4, -28.4, -21.2), 0, 0.3))
    p.append(part(s.box(-8.3, 6.7, -27.4, -21.2), 0.3, 0.6))
    p += [part(s.circle(a, -25.8, 0.48, 14), 0.6, 9.1) for a in row]
    p += [part(s.circle(a, -23.3, 0.48, 14), 0.6, 9.1) for a in (row[0], row[-1])]
    p.append(part(s.box(-4.6, 3.5, -23.4, -21.2), 0, 9.1))
    p.append(part(s.box(-8.1, 6.4, -27.0, -21.2), 9.1, 11.0))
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
