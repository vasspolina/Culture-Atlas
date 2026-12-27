"""National Museum of Liberia, Broad Street at Buchanan Street, Monrovia: the old Supreme Court building.

From photographs of the front from Broad Street (Music in Africa's page on the museum, aroundus.com and two on Flickr:
square on, and from the west with the Centennial Pavilion beside it) and Esri's aerial view. OpenStreetMap maps the
building without a name, at the corner of the block it tags as the museum; its outline is used here. The front: an
arcade of seven round arches on a plinth, an open gallery on posts above it under a lean-to roof, and a third storey
set back behind the lean-to with six small windows, under a gable roof whose ridge runs along the street. A covered
stair climbs the west gable. The white hall to the west is the Centennial Pavilion, not the museum, and is left out.
All heights are estimates from the bays (about 3.7 m) and the storeys. The low back wing is known only from the aerial.
`along` runs up Broad Street from west to east, from the west corner of the front; `out` runs towards the street.
"""


def draw(h):
    k = 111320 * 0.99393
    s = h.site(108.4, h.pin[0] - 41.6 / 111320, h.pin[1] - 4.9 / k)
    part = h.part
    L, D, A = 25.6, 16.1, 3.4
    p = [part(s.box(0, L, -D, 0), 0, 1.0),                              # the plinth
         part(s.box(0, L, -D, -A), 1.0, 12.4),                          # the body, three storeys
         part(s.box(-0.7, L + 0.7, -D - 0.6, -A + 0.6), 12.4, 15.4, 3.0, 'gabled')]
    # The arcade: eight piers, the band with the arches over them, and the gallery's posts.
    bay = (L - 0.8) / 7
    for i in range(8):
        a = i * bay
        p.append(part(s.box(a, a + 0.8, -0.8, 0), 1.0, 4.0))
        p.append(part(s.box(a + 0.28, a + 0.52, -0.4, -0.16), 6.8, 9.3))
    p.append(part(s.box(0, L, -0.8, 0), 4.0, 6.8))                      # over the arches, up to the gallery's parapet
    p.append(part(s.box(0, L, -A, -0.8), 5.6, 6.0))                     # the gallery's floor
    lean = part(s.box(-0.7, L + 0.7, -A, 0.7), 9.3, 10.4, 1.0, 'skillion')
    lean[5] = 198.4
    p.append(lean)
    # The steps to the door, in the third bay.
    for i in range(3):
        p.append(part(s.box(8.0, 11.2, 0, 1.8 - 0.6 * i), 0.33 * i, 0.33 * (i + 1)))
    # The stair on the west gable.
    for i in range(5):
        p.append(part(s.box(-1.5, 0, -11.5 + 1.5 * i, -10.0 + 1.5 * i), 0, 6.0 - 1.1 * i))
    # The back wing.
    p.append(part(s.box(6.7, 18.1, -21.2, -D), 0, 6.0))
    outline = [(19.4, -49.7), (-4.9, -41.6), (0.2, -26.3), (6.6, -28.4), (8.2, -23.5), (19.0, -27.2), (18.3, -29.2), (25.5, -31.6)]
    o = [[round(h.pin[1] + e / k, 6), round(h.pin[0] + n / 111320, 6)] for e, n in outline]
    # Its mark: the roof, the small windows, the gallery's posts and the arches.
    mark = ['.#########.',
            '###########',
            '##.##.##.##',
            '###########',
            '#..#..#..#.',
            '###########',
            '###########',
            '#..##..##.#',
            '#..##..##.#']
    return {'o': [o + [o[0]]], 'p': p, 'v': 18, 'g': mark}
