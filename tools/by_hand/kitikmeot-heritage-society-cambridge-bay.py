"""Kitikmeot Heritage Society, Cambridge Bay (Iqaluktuuttiaq), Nunavut: the May Hakongak Community Library and Cultural
Centre, which has no building of its own. It sits inside Kiilinik High School, 23 Omingmak Street (Taylor Architecture
Group, Yellowknife; opened 2002 after the old school burned in 1998), so the school is what is drawn here.

The school is one low, rounded volume, shaped from studies of sun, wind and drifting snow so that it turns its back to the
wind: a lens-shaped plan with a round east end and a squarer west end, a barrel-curved metal wall, a band of clerestory
glass all round, and one broad roof with rows of skylights. Sources: OpenStreetMap way 510568143 (building=school, inside
the school grounds way 510571182; the society and library nodes 4995642814 and 10968376962 lie inside it), Esri World
Imagery at zoom 17 (the outline matches the roof; the east end may stand a few metres further east), the Commons photograph
43_Kiilinik_High_School.JPG (the entrance front from the south-west), and the architects' own photographs (the round east
end in snow; the squared north-west end with its tall ribbed face and the sculpture of poles).

Published: opening year, a footprint of about 4,000 m2 (the architects); the outline (OpenStreetMap; about 3,300 m2 as
mapped). Estimated from the photographs, by the 2.1 m entrance doors: the curved wall about 3.7 m, the clerestory and roof
edge about 4.8 m on the entrance front, rising to about 7 m on the back (the roof is seen from the ground in front, and the
clerestory stands taller at the back); the squared north-west block, which rises full height to the roof, about 7 m.

`along` runs with the long axis toward the round east end (bearing 130), `out` toward the entrance front (south-west),
from the middle of the outline. The camera looks north-east at the entrance front.
"""

# OpenStreetMap way 510568143, [lon, lat]
OUTLINE = [[-105.056223, 69.1186937], [-105.0558153, 69.1186975], [-105.0555418, 69.118795], [-105.0553379, 69.1187511],
           [-105.0548551, 69.1185828], [-105.0543884, 69.1184203], [-105.0543401, 69.1183457], [-105.0543616, 69.1182597],
           [-105.0544474, 69.118187], [-105.0546727, 69.118122], [-105.0549017, 69.1181205], [-105.0549624, 69.1181201],
           [-105.0551394, 69.1181296], [-105.055633, 69.1182386], [-105.0559816, 69.1183706], [-105.0561855, 69.1184987],
           [-105.0562445, 69.1186153], [-105.056223, 69.1186937]]
BEARING = 130


def draw(h):
    part = h.part
    s = h.site(BEARING, 69.11845, -105.05525)
    pts = [s.of(q) for q in OUTLINE[:-1]]
    a0, a1 = min(a for a, o in pts), max(a for a, o in pts)
    o0, o1 = min(o for a, o in pts), max(o for a, o in pts)
    ca, co = (a0 + a1) / 2, (o0 + o1) / 2

    def inset(d):
        fa, fo = 1 - 2 * d / (a1 - a0), 1 - 2 * d / (o1 - o0)
        return s.ring([(ca + (a - ca) * fa, co + (o - co) * fo) for a, o in pts])

    p = []
    # The barrel-curved wall: straight up, then curving in at its shoulder.
    p.append(part(OUTLINE, 0, 2.8))
    p.append(part(inset(0.7), 2.8, 3.7))
    # Clerestory and roof: one broad plane, 4.8 m at the entrance front, rising to about 7 m at the back, its edge
    # standing a little proud of the shoulder.
    p.append([[inset(0.4)], 3.7, 7.0, 2.2, 'skillion', (BEARING + 90) % 360, 0])
    # The squared north-west end: a block set square to the compass, its north and west faces running full height to
    # the roof (east and north metres from the frame's origin).
    n = h.site(90, 69.11845, -105.05525)
    nw = [(-38.0, 27.2), (-22.2, 27.2), (-22.2, 12.0), (-37.6, 12.0)]
    nw = [s.of(n.at(e, -nn)) for e, nn in nw]
    p.append(part(s.ring(nw), 0, 7.2))

    g = ['...........',
         '......###..',
         '..########.',
         '###########',
         '#..#..#..##',
         '###########',
         '##########.']
    return {'o': [OUTLINE], 'p': p, 'v': (BEARING - 90) % 360, 'g': g}
