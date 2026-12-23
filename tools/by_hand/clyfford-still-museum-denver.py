"""Clyfford Still Museum, 1250 Bannock Street, Denver (Allied Works Architecture, Brad Cloepfil; designed from 2006,
opened 18 November 2011), immediately west of the Denver Art Museum's Hamilton Building, which is drawn in
denver-art-museum-denver.py and does not take in this building.

A closed two-storey block of board-formed concrete: the archive, library, studio and storage on the ground floor, the
nine galleries above it, six of them lit from above through skylights over a perforated concrete ceiling. Along the
west half of the north front, which faces the grove and the path in from West 13th Avenue, the ground floor is glass set
back under the upper storey, which reaches out over it; the east end of that front is solid concrete from the ground
to the cornice.

Sources: OpenStreetMap (the outline, about 40 by 36 m, and the skylight strips on the roof, at 9 to 10 m); the Esri
aerial view (the outline, the three rows of skylight strips and two larger glazed lights in the middle row, the plain
roof of the south-east corner); photographs on Wikimedia Commons: "GlyffordStillMuseum.jpg" (the north front from the
path through the grove), "GlyffordStillMuseum1.jpg" and "Clyfford Still Museum by CSM staff.jpg" (the north front from
the north-east, with the set-back glass under the overhang towards the west corner).

Published: 28,500 sq ft on two storeys; galleries up to 17 ft (5.2 m) high, the concrete screen hung 4 ft (1.2 m)
below the skylights (Architectural Record, Allied Works). Estimated: the ground floor 4.3 m to the soffit (from
people in the photographs), the cornice at 12 m (the upper storey about twice the ground floor's height in the
photographs; OpenStreetMap's 10 m is low for 17 ft galleries with a light well above), the south-east corner 11 m
(lower on OpenStreetMap; not seen in a photograph), the set-back of the glass 3 m, the overhang reaching from the west
corner to just east of the entrance, the skylights 0.4 m over the roof. Plans: the outline and skylight strips as
mapped.

`along` runs north, `out` runs east, from the pin, which stands on the building near its middle.
"""

OUTLINE = [(-104.99008, 39.736454), (-104.989608, 39.73646), (-104.989614, 39.736332), (-104.989604, 39.736135),
           (-104.990078, 39.736134), (-104.99008, 39.736454)]

SOFFIT = 4.3     # underside of the upper storey
CORNICE = 12.0
SE_TOP = 11.0

# Skylight strips, as OpenStreetMap maps them: (along from, along to, out from, out to).
LIGHTS = [
    (-15.8, -13.8, -14.4, -7.2), (-12.7, -10.7, -14.4, -7.2), (-9.7, -7.7, -14.4, -7.2), (-6.7, -4.7, -14.4, -7.1),
    (-15.9, -13.8, -5.5, 5.4), (-12.8, -10.7, -5.5, 5.4), (-9.8, -7.7, -5.5, 5.4), (-6.7, -1.7, -5.5, 5.4),
    (-0.6, 1.6, -5.5, 5.4), (2.6, 7.6, -5.5, 5.4), (8.7, 10.7, -5.5, 5.4), (11.7, 13.7, -5.6, 5.3),
    (14.5, 16.6, -5.6, 5.3), (14.7, 16.7, 7.1, 15.9), (11.7, 13.7, 7.0, 15.9), (8.7, 10.7, 7.1, 15.8),
    (5.7, 7.6, 7.0, 15.8)]


def draw(h):
    s = h.site(0)
    part = h.part
    outline = OUTLINE[:-1]
    pts = [s.of(p) for p in outline]          # (along, out) of the mapped corners
    o = s.ring(pts)
    p = []
    # The ground floor: solid on the south half and at the east end of the north front; glass set back 3 m under the
    # overhang along the west half of the north front and the north half of the west side.
    p.append(part(s.box(-17.5, 0.0, -19.9, 20.4), 0, SOFFIT))
    p.append(part(s.box(0.0, 15.3, -17.0, 3.0), 0, SOFFIT))
    p.append(part(s.ring([(0.0, 3.0), (18.5, 3.0), (18.8, 20.3), (4.6, 19.8), (0.0, 19.9)]), 0, SOFFIT))
    # The upper storey, the galleries: the whole outline, to the cornice; the south-east corner a little lower.
    p.append(part(s.ring([(18.1, -20.1), (18.8, 20.3), (4.6, 19.8), (4.6, 7.0), (-17.5, 7.0), (-17.5, -19.9)]),
                  SOFFIT, CORNICE))
    p.append(part(s.ring([(4.6, 7.0), (4.6, 19.8), (-17.4, 20.6), (-17.5, 7.0)]), SOFFIT, SE_TOP))
    # The skylights over the galleries.
    for a0, a1, o0, o1 in LIGHTS:
        p.append(part(s.box(a0, a1, o0, o1), CORNICE, CORNICE + 0.4))
    g = [
        "...........",
        "###########",
        "###########",
        "#.#######.#",
        "#.#######.#",
        "###########",
        "###########",
        "####.......",
        "####.#.#.#.",
        "####.#.#.#.",
    ]
    return {'o': [o], 'p': p, 'v': 180, 'g': g}
