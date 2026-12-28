"""Ota Memorial Museum of Art, Harajuku (opened in 1980): a small brown brick museum under two low tiled roofs with deep eaves.

The plan is OpenStreetMap's outline (it follows the roof edge), corrected by the aerial picture of Japan's mapping agency, which
shows the roofs: over the right-hand block a ridge with a hipped skirt at each end, over the left-hand block a sloping skirt round
a sunk flat with the plant. The height, 11.2 m, is the city's 3D model's (Project PLATEAU). Street photographs show the corner,
the entrance front and the long side. Estimated from them: eaves 8 m, walls 1 m inside the eaves, balcony 3.7 m.
`along` runs north-east (50.1 degrees) with the entrance front, `out` south-east to the street.
"""

def draw(h):
    s = h.site(50.1, 35.669376, 139.704918)
    LEFT, RIGHT, FRONT, BACK = 230.1, 50.1, 140.1, 320.1      # the way a slope falls

    def slope(pts, low, high, fall):
        q = h.part(s.ring(pts), low - 0.35, high, round(high - low, 2), 'skillion')
        q[5] = fall
        return q

    p = [
        h.part(s.box(-6.6, -2.6, -12, 3.9), 0, 7.7),             # the left block
        h.part(s.box(-2.6, -0.8, -12, 2.2), 0, 7.7),             # the recess of the entrance
        h.part(s.box(-0.8, 8.4, -12, 5.2), 0, 7.7),              # the right block
        h.part(s.box(-3.4, -0.8, 2.2, 5), 3.5, 4.6),             # the balcony over the door
        h.part(s.box(-5.5, -0.8, 3.9, 7), 0, 0.5),               # the landing before it
    ]
    # The right-hand roof: its ridge runs back from the street; the skirt turns round both ends below a small gable.
    e0, e1, f, b, t = -1.9, 9.3, 6.2, -12.8, 2.5
    q = h.part(s.box(e0, e1, b + t, f - t), 7.65, 11.2, 3.2, 'gabled')
    p.append(q)
    for o, i, fall in ((f, f - t, FRONT), (b, b + t, BACK)):
        p += [slope([(e0, o), (e1, o), (e1 - t, i), (e0 + t, i)], 8, 9.43, fall),
              slope([(e0, o), (e0 + t, i), (e0, i)], 8, 9.43, LEFT),
              slope([(e1, o), (e1 - t, i), (e1, i)], 8, 9.43, RIGHT)]
    # The left-hand roof: the skirt on the lane and the street side, the sunk flat behind it.
    p += [
        slope([(-7.6, 4.9), (-5.2, 2.5), (-5.2, -12.8), (-7.6, -12.8)], 8, 9.37, LEFT),
        slope([(-7.6, 4.9), (-1.9, 4.9), (-1.9, 2.5), (-5.2, 2.5)], 8, 9.37, FRONT),
        h.part(s.box(-5.2, -1.9, -12.8, 2.5), 7.65, 8.1),
    ]
    o = [(-7.6, -12.8), (9.3, -12.8), (9.3, 6.2), (-1.9, 6.2), (-1.9, 4.9), (-7.6, 4.9)]
    mark = ['...##......',
            '..####.##..',
            '.#########.',
            '###########',
            '.###.#####.',
            '.###.#####.',
            '.###.#####.',
            '.###.#####.']
    return {'o': [s.ring(o)], 'p': p, 'v': 350, 'g': mark}
