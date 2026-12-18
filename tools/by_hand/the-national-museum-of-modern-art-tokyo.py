"""The National Museum of Modern Art, Tokyo (MOMAT), 3-1 Kitanomaru-koen (Yoshiro Taniguchi, 1969; enlarged and
renovated 1999-2002).

Sources: the photographs on Wikimedia Commons, "National Museum of Modern Art, Tokyo (2).jpg" and "National Museum of
Modern Art Tokyo.jpg" (from the crossing east of the building) and "National Museum of Modern Art Tokyo 191009a.jpg"
(across Daikan-cho-dori), with Esri aerial imagery and OpenStreetMap's footprint (way 43934324). Published: four storeys
above ground and one below, reinforced concrete, building area 4,511.62 m2 (Ministry of the Environment's facility
summary). Estimated from the photographs: the open ground storey with its columns at 4.8 m; the heavy band of the second
floor, which wraps round the east end, to 8.2 m; the deep eave with exposed rafters at 18.6-20.2 m; the blank east end
wall, with its gently arched top, at 22 m on its front corner and about 23 m at its crown; the low roof behind the eave, to about 21.6 m.
The footprint is OpenStreetMap's, which matches the aerial view: the main block, 79 m by 31 m under its eave, and a low
glazed strip, the 2002 entrance hall, in front of its western half.

`along` runs along the street front from the west end to the east end (bearing 66.5); `out` runs from the back towards
Daikan-cho-dori and the moat. The front, under the eave, is at out = 12; the east end wall at along = 50.5 to 52.
"""


def draw(h):
    s = h.site(66.5)
    part = h.part
    p = []
    # The ground storey: glass set back behind the columns; the east end stands open on columns, with the stair.
    p.append(part(s.box(-27, 44, -19.4, 8), 0, 4.8))
    # The low glazed entrance hall of 2002 in front of the western half, under a flat roof.
    p.append(part(s.box(-27, 2.5, 8, 20.5), 0, 8.2))
    p.append(part(s.box(2.5, 8.8, 8, 18.4), 0, 8.2))
    # The columns under the band: along the front of the eastern half, and under the east end.
    for a in (14, 22, 30, 38, 46):
        p.append(part(s.box(a - 0.8, a + 0.8, 9.6, 11.2), 0, 4.8))
    for o in (-14, -4, 4):
        p.append(part(s.box(49.4, 51.0, o - 0.8, o + 0.8), 0, 4.8))
    # The heavy band of the second floor, projecting at the front and wrapping round the east end.
    p.append(part(s.box(-27, 52, -19.4, 12), 4.8, 8.2))
    # The upper galleries: a white wall with a ribbon of windows under the eave, set back behind the band.
    p.append(part(s.box(-25.5, 50.5, -18.4, 8.5), 8.2, 18.6))
    # The deep eave, the full length of the front.
    p.append(part(s.box(-27, 50.5, -19.4, 12), 18.6, 20.2))
    # The low roof behind the eave, rising to a shallow crown.
    p.append(part(s.box(-25.5, 50.5, -17, 6), 20.2, 21.0))
    p.append(part(s.box(-25.5, 50.5, -12, 1), 21.0, 21.6))
    # The blank east end wall that carries the museum's name: higher than the eave, its top a gentle arch.
    p.append(part(s.box(50.5, 52, -19.4, 12), 8.2, 22.0))
    p.append(part(s.box(50.5, 52, -16, 8.5), 22.0, 22.7))
    p.append(part(s.box(50.5, 52, -11, 3.5), 22.7, 23.2))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(139.7547772, 35.6907542), (139.7547936, 35.6907237), (139.7549679, 35.6907853), (139.7550903, 35.6905569),
               (139.7546522, 35.6904021), (139.7546801, 35.6903501), (139.7546163, 35.6903276), (139.7546258, 35.6903099),
               (139.7543264, 35.690204), (139.7541503, 35.6905326)]
    o = [[round(x, 7), round(y, 7)] for x, y in outline]
    # Its mark: the front from the street, the long eave and band, and the tall blank end wall on the right.
    mark = ['.......####',
            '###########',
            '.#.#.#.####',
            '.##########',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.']
    # Seen from the crossing east of the building, as in the photographs: the camera looks north-west at the front and
    # the east end wall.
    return {'o': [o + [o[0]]], 'p': p, 'v': 305, 'g': mark}
