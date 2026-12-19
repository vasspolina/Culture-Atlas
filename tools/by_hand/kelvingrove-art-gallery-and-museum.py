"""Kelvingrove Art Gallery and Museum, Glasgow (J. W. Simpson and E. J. Milner Allen, competition 1892, opened 1901).

A symmetrical red sandstone building in a Spanish Baroque manner: a three-storey central block, boat-shaped in plan,
holding the vaulted Centre Hall under a tall slate roof; two tall four-stage towers flanking the north porch on the park
side; a five-bay, three-storey Argyle Street front with mansard roofs, two corner towers and a single-storey porte
cochere; low linking sections over the top-lit East and West Courts; and an end pavilion at each side with turrets at
its corners (Historic Environment Scotland listing LB33071). Sources: OpenStreetMap's outline (way 26605473, which is
right and is kept here, re-expressed in metres); photographs on Wikimedia Commons: the 2025 aerial from over Argyle
Street, the views from the University of Glasgow tower and across the park ("Roofscape ... (6056109621)"), and the
Argyle Street front from its south-west corner. Published: the north towers 167 ft (51 m) to the finials and 118 ft
(36 m) to their roofs (SkyscraperPage). Estimated from the photographs: the Centre Hall roof (ridge 31 m), the south
block (cornice 18 m, mansard 24 m), the south corner towers (39 m to the tip), the links (parapet 15 m, glazed roofs to
19 m), the pavilions (19 m, roofs to 23 m) and their turrets (27 and 30 m).
`along` runs north-east, from Argyle Street through the porte cochere and the Centre Hall to the north porch and the
park; `out` runs south-east, along the long front, towards Kelvin Way and the East Court. The building is symmetrical
about out = 0; the porte cochere stands at along = -32, the north porch at along = 40, the pavilions end at out = +-68.
"""

OUTLINE = [(39.7, -4.1), (39.7, 3.5), (40.2, 3.5), (40.2, 5.9), (36.4, 5.9), (32.7, 5.9), (32.8, 9.8), (33.8, 9.8),
           (33.8, 18.9), (32.8, 18.9), (20.8, 19.0), (20.9, 48.9), (25.3, 48.9), (25.3, 51.7), (26.4, 54.8), (26.5, 56.4),
           (26.4, 58.1), (25.3, 61.2), (25.3, 63.8), (20.3, 63.8), (20.3, 68.3), (14.3, 68.4), (14.3, 67.3), (-14.3, 67.4),
           (-14.3, 68.1), (-20.0, 68.1), (-20.1, 63.7), (-22.7, 63.7), (-22.7, 64.0), (-24.8, 64.0), (-24.8, 61.5),
           (-25.8, 58.3), (-26.0, 56.5), (-25.9, 54.8), (-24.8, 51.6), (-24.9, 49.1), (-20.1, 49.1), (-20.2, 19.2),
           (-23.7, 19.2), (-23.7, 19.6), (-29.4, 19.6), (-29.4, 19.2), (-29.4, 14.9), (-31.2, 14.9), (-31.2, 10.4),
           (-31.2, 9.6), (-32.1, 9.6), (-32.1, -10.4), (-31.3, -10.4), (-31.3, -10.9), (-31.3, -15.2), (-29.5, -15.2),
           (-29.5, -18.9), (-29.5, -19.6), (-23.8, -19.6), (-23.8, -19.0), (-20.3, -19.0), (-20.2, -48.8), (-24.7, -48.8),
           (-24.7, -51.6), (-25.8, -53.9), (-26.2, -56.4), (-25.8, -58.9), (-24.8, -61.3), (-24.8, -64.3), (-22.5, -64.3),
           (-22.5, -63.8), (-19.8, -63.9), (-19.8, -68.3), (-14.0, -68.4), (-14.0, -67.8), (14.3, -67.8), (14.3, -68.6),
           (20.6, -68.6), (20.6, -67.8), (20.6, -63.8), (22.6, -63.8), (22.6, -64.1), (25.3, -64.1), (25.3, -61.1),
           (26.5, -58.0), (26.5, -54.8), (25.3, -51.7), (25.4, -48.7), (20.6, -48.7), (20.7, -19.1), (32.7, -19.1),
           (33.7, -19.1), (33.7, -10.1), (32.7, -10.1), (32.7, -6.1), (36.3, -6.1), (40.1, -6.2), (40.1, -4.1)]


def draw(h):
    s = h.site(57.3, 55.86858, -4.29063)
    part = h.part
    p = []
    # The central block between the courts, three storeys, to its parapet.
    p.append(part(s.box(-20.2, 21.0, -19.0, 19.0), 0, 18.0))
    # The Centre Hall rising out of it under its tall hipped slate roof, ridge running from Argyle Street to the park.
    p.append(part(s.box(-16.0, 25.0, -10.0, 10.0), 0, 31.0, 11.0, 'hipped'))
    # Argyle Street: the three-storey front block with its mansard roofs and pedimented centre dormer.
    p.append(part(s.box(-29.4, -18.0, -14.9, 14.9), 0, 18.0))
    p.append(part(s.box(-29.4, -18.0, -14.9, 14.9), 18.0, 24.0, 6.0, 'mansard'))
    p.append(part(s.box(-29.9, -24.0, -4.5, 4.5), 18.0, 26.0, 5.0, 'gabled'))
    # The single-storey porte cochere of three arches at the head of the steps.
    p.append(part(s.box(-32.1, -29.0, -10.4, 10.4), 0, 9.5))
    # Its two corner towers: square shafts, pyramid roofs, open lanterns and spirelets.
    for o0, o1 in ((-19.6, -14.4), (14.4, 19.6)):
        oc = (o0 + o1) / 2
        p.append(part(s.box(-29.5, -23.7, o0, o1), 0, 27.0))
        p.append(part(s.box(-29.0, -24.2, o0 + 0.5, o1 - 0.5), 27.0, 31.0, 4.0, 'pyramidal'))
        p.append(part(s.circle(-26.6, oc, 1.6, 12), 30.0, 34.0))
        p.append(part(s.circle(-26.6, oc, 1.4, 12), 34.0, 39.0, 5.0, 'cone'))
    # The park front: the tall north porch between the two great towers.
    p.append(part(s.box(21.0, 32.8, -9.8, 9.8), 0, 22.0))
    p.append(part(s.box(32.7, 40.2, -6.1, 5.9), 0, 23.0))
    p.append(part(s.box(32.7, 40.2, -6.1, 5.9), 23.0, 27.0, 4.0, 'gabled'))
    # The two north towers: square shafts to 36 m, a belfry stage, an octagonal lantern and a cupola, 51 m to the finial.
    for o0, o1 in ((-19.1, -9.8), (9.8, 18.9)):
        oc = (o0 + o1) / 2
        p.append(part(s.box(24.0, 33.8, o0, o1), 0, 36.0))
        p.append(part(s.box(25.4, 32.4, o0 + 1.4, o1 - 1.4), 36.0, 41.0))
        p.append(part(s.circle(28.9, oc, 2.8, 8), 41.0, 45.5))
        p.append(part(s.circle(28.9, oc, 2.4, 16), 45.5, 49.0, 3.5, 'dome'))
        p.append(part(s.circle(28.9, oc, 0.6, 8), 49.0, 51.0, 2.0, 'cone'))
    # The linking sections over the East and West Courts: two storeys to a balustrade, glazed roofs behind.
    for sgn in (-1, 1):
        o0, o1 = sorted((sgn * 19.0, sgn * 48.9))
        p.append(part(s.box(-20.2, 20.8, o0, o1), 0, 15.0))
        p.append(part(s.box(-18.0, 18.5, o0 + 1.5, o1 - 1.5), 15.0, 19.5, 4.5, 'hipped'))
        # the end pavilions: raised, with a shallow bowed window on each long front and a hipped roof
        q0, q1 = sorted((sgn * 48.9, sgn * 64.0))
        p.append(part(s.box(-24.9, 25.3, q0, q1), 0, 19.0))
        p.append(part(s.box(-20.0, 20.5, *sorted((sgn * 63.0, sgn * 67.6))), 0, 19.0))
        p.append(part(s.box(-26.0, 26.5, *sorted((sgn * 52.5, sgn * 60.5))), 0, 6.0))
        p.append(part(s.box(-21.0, 21.5, *sorted((sgn * 52.5, sgn * 63.5))), 19.0, 23.0, 4.0, 'hipped'))
        # their turrets: tall ones at the outer corners, lower ones at the corners next to the links, domed
        for a0, a1 in ((-20.0, -14.2), (14.3, 20.5)):
            r0, r1 = sorted((sgn * 62.4, sgn * 68.4))
            ac, rc = (a0 + a1) / 2, (r0 + r1) / 2
            p.append(part(s.box(a0, a1, r0, r1), 0, 25.0))
            p.append(part(s.circle(ac, rc, 2.2, 12), 25.0, 27.0))
            p.append(part(s.circle(ac, rc, 2.0, 16), 27.0, 30.0, 3.0, 'dome'))
        for a0, a1 in ((-24.9, -20.0), (20.5, 25.3)):
            r0, r1 = sorted((sgn * 48.9, sgn * 53.8))
            ac, rc = (a0 + a1) / 2, (r0 + r1) / 2
            p.append(part(s.box(a0, a1, r0, r1), 0, 23.0))
            p.append(part(s.circle(ac, rc, 1.8, 16), 23.0, 27.0, 2.5, 'dome'))
    ring = [s.at(a, o) for a, o in OUTLINE]
    # Its mark: the twin towers over the central block, the long front and the pavilion turrets at the ends.
    mark = ['...#...#...',
            '...#...#...',
            '..###.###..',
            '..###.###..',
            '#.###.###.#',
            '#.#######.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from Argyle Street, as in most photographs: the camera looks north-east, the towers rising behind.
    return {'o': [ring + [ring[0]]], 'p': p, 'v': 57, 'g': mark}
