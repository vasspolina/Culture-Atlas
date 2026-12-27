"""Science Gallery Bengaluru, 10-11 Bellary Road, Sanjaynagar (open to the public since January 2024).

From the gallery's own photograph of the forecourt (its venue page: the long pink wall sloping up to brick boxes that
hang over it, the grey roof behind, the grey gate house), its photographs of the covered activity hall and the patio, and
Esri's aerial picture, which gives every roof's place. OpenStreetMap maps the whole gallery as one outline with three
levels; that outline is kept as the ground. No height is published: the heights here are estimates, scaled from the
forecourt photograph with the places the aerial gives, good to about 2 m. `along` runs from the back towards Bellary Road
(bearing 106); `out` runs south, towards the forecourt; the south wall is at out = 14.4.
"""


def draw(h):
    s = h.site(106, 13.0256, 77.5846)
    part = h.part
    p = []
    # The low front along the road: the pink wall's block, and the lighter cafe strip before it.
    p.append(part(s.box(23, 34, -13, 14.4), 0, 4.6))
    p.append(part(s.box(34, 42, -15.5, 12), 0, 3.8))
    # The body behind the brick, and the wall that slopes from it down to the front block, in steps.
    p.append(part(s.box(-12, 21, -16, 13), 0, 10.6))
    for k in range(6):
        p.append(part(s.box(6.5 + 2 * k, 8.5 + 2 * k, 14.4, 15.2), 0, 9.6 - 0.8 * k))
    p.append(part(s.box(-12, 23, 12.4, 14.4), 0, 5.6))
    # The brick boxes: two on the forecourt, two more to the road, the northern one lower at the back of the front block.
    p.append(part(s.box(-12, 6.5, 6.2, 15.6), 6.0, 12.2))
    p.append(part(s.box(8.5, 25.5, 4.2, 14.4), 5.6, 12.0))
    p.append(part(s.box(8.5, 23, -13, 4.2), 4.6, 11.4))
    p.append(part(s.box(5, 21.5, -22, -13.6), 0, 11.0))
    p.append(part(s.box(-11.5, 4.5, -23.5, -16), 0, 11.6))
    p.append(part(s.box(21.5, 27, -20.5, -13), 0, 4.6))
    # The top-lit hall in the middle: a grey rim and the white roof inside it.
    p.append(part(s.box(-10.5, 8.5, -16, 6.2), 10.6, 14.0))
    p.append(part(s.box(-7.5, 4, -12.3, 2.6), 14.0, 14.6))
    # The back block, with its stair head, and the service rooms behind it.
    p.append(part(s.box(-21.5, -12, -15, 13), 0, 12.6))
    p.append(part(s.box(-21.5, -16.5, 7.6, 13), 12.6, 15.4))
    p.append(part(s.box(-34, -12, -22, -13.5), 0, 8.0))
    p.append(part(s.box(-36, -22, 2.5, 13), 0, 4.0))
    # The covered activity hall beside the patio: a flat roof on columns, open on its sides.
    hall = [(-30, 16), (-5.2, 14.9), (-3.6, 32.5), (-28, 34)]
    p.append(part(s.ring(hall), 5.0, 6.2))
    for a in (-28, -20, -12, -5.5):
        for o in (16.6, 32):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 5.0))
    # The gate house in the forecourt.
    p.append(part(s.box(18, 22, 15.4, 32), 0, 3.2))
    outline = [(-24.2, 29.5), (-0.5, 22.8), (23.8, 15.2), (24.8, 18.5), (33.7, 16.0), (30.8, 5.9), (38.8, 3.6),
               (32.9, -17.2), (30.8, -16.6), (28.9, -23.1), (-3.7, -13.9), (-34.4, -5.2), (-31.3, 5.8), (-17.3, 1.8),
               (-13.6, 14.8), (-27.2, 18.7)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the brick boxes over the sloping wall.
    mark = ['.....##....',
            '###.######.',
            '###.######.',
            '###.######.',
            '.....#.....',
            '..#######..',
            '###########',
            '###########']
    # Seen from the forecourt, as in the gallery's photograph: the camera looks north-west.
    return {'o': [o + [o[0]]], 'p': p, 'v': 320, 'g': mark}
