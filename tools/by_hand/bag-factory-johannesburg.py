"""Bag Factory Artists' Studios, 10 Mahlathini Street (formerly Minnaar Street), Fordsburg/Newtown, Johannesburg: the
disused Speedy Bag Factory, a single-storey factory warehouse that the studios have occupied since 1991 and bought in
2020 (architect and date of the factory not published).

Which building: the address puts it on the short block of Mahlathini Street between Malherbe and Quinn Streets, and In
Your Pocket's listing pins it at -26.20361, 28.02702, on that block. The studios' own street photograph (In Your Pocket
gallery 130396: a white-painted brick front with steel windows each side of a roller door, the sign, "10 MAHLATINI ST"
painted on the pavement) shows a front in full winter sun, so it faces north and stands on the south side of the
street. Of the warehouses there, the one drawn is the second from Malherbe Street: about 31 m of frontage under an
old red corrugated roof patched with new sheets in the Esri satellite view and under a new grey roof in Google's,
which fits the roof work the studios report (phase one finished in 2021). OpenStreetMap maps it only inside one outline
for the whole row (way 766480095), unnamed. The record's pin, -26.2045, 28.0289, lies about 270 m east-south-east, in
Newtown; the building's centre is at about -26.20388, 28.02630.

Published: single storey, high ceilings, timber roof trusses under corrugated sheeting (interior photographs on the
same listing). Estimated: the plan, traced from the satellite views (about 29 m east to west, 21 m deep at the west
end and 28 m at the east, the south wall following the slant of Barney Simon Road); the front's height, about 6 m,
scaled from the pedestrian door in the street photograph; the eaves (5.5 m) and the hipped roof's ridge (7.5 m), from
the parapet hiding the roof in that photograph.

`along` runs east-north-east along the Mahlathini Street front from its north-west corner; `out` runs south, into the
block, toward Barney Simon Road.
"""

# Corners traced from the satellite views, [lon, lat]: north-west, north-east, south-east, south-west.
CORNERS = [[28.0261472, -26.2037885], [28.0264355, -26.2037572], [28.0264583, -26.2040063], [28.0261539, -26.2039437]]


def draw(h):
    s = h.site(83.0, CORNERS[0][1], CORNERS[0][0])
    part = h.part
    plan = [s.of(c) for c in CORNERS]
    ring = s.ring(plan)
    (a0, o0), (a1, o1) = plan[0], plan[1]
    p = []
    # The warehouse under its low hipped roof of corrugated sheets.
    p.append(part(ring, 0, 7.5, 2.0, 'hipped'))
    # The white parapet front on Mahlathini Street, standing a little above the eaves.
    p.append(part(s.ring([(a0, o0), (a1, o1), (a1, o1 + 0.4), (a0, o0 + 0.4)]), 0, 6.0))
    # Its mark: the front, the sign over the roller door between two steel windows.
    mark = ['....###....',
            '###########',
            '...........',
            '.##.###.##.',
            '.##.###.##.',
            '....###....',
            '....###....',
            '###########']
    # Looking south across Mahlathini Street at the front.
    return {'o': [ring], 'p': p, 'v': 173, 'g': mark}
