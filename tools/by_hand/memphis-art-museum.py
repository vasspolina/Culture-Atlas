"""Memphis Art Museum, 55 South Front Street, Memphis (Herzog & de Meuron with archimania, landscape OLIN; built
2023-2026, opened 6 December 2026). The former Memphis Brooks Museum of Art, moved from Overton Park; the pin stands on
this new downtown building, not the old one.

The building fills the block between Front Street (east), Monroe Avenue (north), Union Avenue (south) and Riverside
Drive (west), on the bluff. It is a low square box of pale banded brick over mass timber, one tall storey above Front
Street, around an open courtyard (Hyde Square). Its whole roof is a planted garden with a few boxes standing on it:
an open timber event pavilion to the north-west, a stainless-steel box near Front Street, a box to the south-west
(pink from the river, with plant on its roof) and two smaller boxes to the north-east. On the river side the bluff is
rebuilt as a plinth about 9 m high, with the amphitheatre cut into it, so the west face stands about 19 m above
Riverside Drive. The map is flat, so the model stands at Front Street's level and leaves the plinth out.

Sources: OpenStreetMap way 1538417605 (tagged building=construction, three levels), a four-cornered outline of the
block that the model takes as its footprint. Photographs seen (designboom, December 2026, Iwan Baan and Houston
Cofield): the vertical aerial over the roof, which gives every rooftop box's place and size, scaled to that outline;
two views from the north-east down Front Street; the entrance from the street; Hyde Square; the amphitheatre; the
west face from the riverfront. Published: 123,500 sq ft of floor, a 10,000 sq ft courtyard, a 50,000 sq ft roof
garden, a single-level gallery loop round the courtyard. Estimated: every height. The Front Street wall is about 9 m,
from a person on the entrance steps; the pavilion and the boxes rise 4.5 to 6 m above the roof, from the railings in
the north-east views and the west face; the courtyard's edge is drawn as a low rim.

Frame: h.site(18.4) at the building's south-west corner (Union Avenue and Riverside Drive): `along` runs north up
Front Street, 0 to 89; `out` runs east-south-east towards Front Street, 0 to 89.8; in metres.
"""

LAT, LON = 35.1439738, -90.0559616     # south-west corner, OpenStreetMap
OUTLINE = [[-90.0556502, 35.1447335], [-90.0559616, 35.1439738], [-90.0550274, 35.1437178],
           [-90.054716, 35.1444776], [-90.0556502, 35.1447335]]
L, W = 89.0, 89.8                       # along, out
ROOF = 9.0                              # roof garden and parapet above Front Street
COURT = (37.5, 50.7, 20.5, 57.1)        # the open courtyard: along, along, out, out
RIM = (32.7, 55.3, 15.2, 62.1)          # the sloping roof edge round it, seen white from above
INSET = 88.3                            # the glazed ground floor on Front Street, under the brick band


def draw(h):
    s = h.site(18.4, LAT, LON)
    part = h.part
    p = []
    a0, a1, o0, o1 = COURT
    # The box, in four pieces round the courtyard; on Front Street the glass ground floor stands back under the brick.
    for box in ((0, a0, 0, INSET), (a1, L, 0, INSET), (a0, a1, 0, o0), (a0, a1, o1, INSET)):
        p.append(part(s.box(*box), 0, ROOF))
    p.append(part(s.box(0, L, INSET, W), 4.2, ROOF))
    # The courtyard's rim: a low ring of roof just above the garden.
    r0, r1, q0, q1 = RIM
    for box in ((r0, a0, q0, q1), (a1, r1, q0, q1), (a0, a1, q0, o0), (a0, a1, o1, q1)):
        p.append(part(s.box(*box), ROOF, ROOF + 1.2))
    # The entrance canopy on Front Street, opposite the courtyard.
    p.append(part(s.box(34.9, 55.1, W, W + 3.8), 5.4, 7.0))
    # The event pavilion, north-west: an open timber hall under a broad flat roof with a raised middle.
    p.append(part(s.box(56.2, 83.0, 6.4, 34.1), ROOF, 13.6))
    p.append(part(s.box(54.2, 85.0, 4.4, 36.1), 13.6, 14.4))
    p.append(part(s.box(55.1, 81.7, 14.0, 35.9), 14.4, 15.2))
    # The stainless-steel box behind the canopy.
    p.append(part(s.box(37.0, 51.9, 63.0, 85.8), ROOF, 15.0))
    # The box to the south-west, with plant on its roof.
    p.append(part(s.box(8.2, 26.2, 14.6, 34.5), ROOF, 14.0))
    # Two smaller boxes to the north-east: a square one and a stair head on the Monroe side.
    p.append(part(s.box(60.8, 76.0, 67.3, 81.7), ROOF, 14.5))
    p.append(part(s.box(78.4, 87.9, 53.0, 61.2), ROOF, 13.5))
    # Its mark: the Front Street side, the long low wall with the canopy, the pavilion and the steel box above.
    mark = ['.####...###',
            '.####...###',
            '###########',
            '###########',
            '###########',
            '##.......##',
            '##.#...#.##']
    # Seen from Front Street, as in the photographs: the camera looks west-north-west at the entrance.
    return {'o': [OUTLINE], 'p': p, 'v': 288, 'g': mark}
