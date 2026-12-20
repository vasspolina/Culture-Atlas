"""Villa of Tomas Bata (Batova vila), Gahurova 292, Zlin, seat of the Thomas Bata Foundation (begun 1909 to plans by
the Vizovice builder Frantisek Novak, reworked during construction and finished 1911 by Jan Kotera, who enlarged the
central hall, simplified the exterior and added the terrace in front of the main facade; garden by F. J. Thomayer).

Sources: the photograph of the garden (south) facade on Wikimedia Commons, "Zlin, vila Tomase Bati (3).JPG"; Esri
World Imagery of the roof; the footprint OpenStreetMap maps from the Czech cadastre (way 55971402, "Vila Tomase Bati",
wikidata Q21598461), which the aerial view confirms and which is kept as the outline. The photograph shows a two-storey
rendered block under a low hipped tiled roof, a canted bay rising through both floors left of the middle with a
balcony, two flat-roofed dormers, a small octagonal lantern with a balustrade and a white lookout on the roof above the
bay, a white pergola on brick piers along the raised terrace, and a single-storey flat-roofed brick wing at the east
end. No heights are published: the storeys (about 4 m and 3.5 m, eaves 8.5 m), the roof (about 30 degrees, ridge
12.8 m), the lantern (top 15.6 m) and the pergola (4.4 m) are estimated from the photograph, scaled by the door.
The plan positions are the cadastral footprint's.

`along` runs east-north-east (bearing 78) along the garden facade, from its west end (along = -13.3) to the east
wing (along = 13); `out` runs south-south-east, out of the house towards the garden: the north wall at out = -6.3 (the
north wing at -8.3), the garden facade at out = 8.7, the bay to 9.8.
"""


def draw(h):
    s = h.site(78, 49.22930, 17.65789)
    part = h.part
    p = []
    eave, ridge = 8.5, 12.8
    # The two-storey house, on the cadastral footprint less the east wing: west block, north wing, canted bay.
    house = s.ring([(-12.4, -6.3), (-5.4, -6.3), (-4.1, -6.7), (-2.7, -6.1), (-2.0, -3.6), (0.6, -3.5), (0.5, -8.3),
                    (10.8, -8.3), (10.8, 8.8), (1.2, 8.7), (-0.6, 9.8), (-4.3, 9.8), (-6.4, 8.7), (-13.3, 8.7),
                    (-13.3, -1.5), (-12.4, -1.5)])
    p.append(part(house, 0, eave))
    # The low hipped roof over the main block, and the lower hipped roof of the north wing behind it.
    p.append(part(s.box(-13.8, 11.2, -6.8, 9.2), eave, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(0.0, 11.2, -8.8, -2.0), eave, 11.6, 11.6 - eave, 'hipped'))
    # The eaves bend out round the canted bay.
    p.append(part(s.ring([(-6.9, 8.7), (-4.5, 10.3), (-0.4, 10.3), (1.7, 8.7)]), eave, 9.4, 0.9, 'hipped'))
    # Two flat-roofed dormers on the garden slope, either side of the bay.
    for a in (-8.6, 3.2):
        p.append(part(s.box(a - 1.3, a + 1.3, 4.6, 7.2), eave, 10.4))
    # The lantern above the bay: an octagonal base, a balustraded platform and a small white lookout.
    la, lo = -2.6, 3.0
    p.append(part(s.circle(la, lo, 1.7, 8), 10.8, 13.8))
    p.append(part(s.circle(la, lo, 1.8, 8), 13.8, 14.6))
    p.append(part(s.box(la - 0.9, la + 0.9, lo - 0.9, lo + 0.9), 14.6, 15.6, 0.3, 'pyramidal'))
    # The single-storey brick wing at the east end, flat-roofed, its porch opening to the garden.
    p.append(part(s.ring([(10.8, -8.3), (12.9, -8.3), (13.0, 0.9), (10.9, 0.9), (10.9, 9.2), (10.8, 9.2)]), 0, 4.6))
    p.append(part(s.box(10.8, 13.0, 0.9, 9.2), 0, 4.6))
    # Kotera's raised terrace before the garden facade, and the pergola: brick piers under a white beam.
    p.append(part(s.box(-13.8, 10.8, 8.7, 12.0), 0, 0.7))
    for a in (-13.4, -7.4, -1.0, 4.8, 10.4):
        p.append(part(s.box(a - 0.35, a + 0.35, 10.7, 11.4), 0.7, 4.2))
    p.append(part(s.box(-13.8, 10.8, 10.6, 11.5), 4.2, 4.5))
    o = s.ring([(-12.4, -1.5), (-12.4, -6.3), (-5.4, -6.3), (-4.1, -6.7), (-2.7, -6.1), (-2.0, -3.6), (0.6, -3.5),
                (0.5, -8.3), (12.9, -8.3), (13.0, 0.9), (10.8, 0.9), (10.9, 9.2), (8.2, 9.2), (8.1, 8.8), (1.2, 8.7),
                (-0.6, 9.8), (-4.3, 9.8), (-6.4, 8.7), (-13.3, 8.7), (-13.3, -1.5)])
    mark = [
        '....#......',
        '...###.....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.###.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 348, 'g': mark}
