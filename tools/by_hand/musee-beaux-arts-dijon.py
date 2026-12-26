"""Musée des Beaux-Arts de Dijon: the museum's part of the Palais des Ducs, the ranges round the Cour de Bar.

Four ranges stand round the court. The museum's own front faces east on the Place de la Sainte-Chapelle; the west range,
with its columned end on the Place de la Libération, is the east wing of the palace's forecourt. The tour de Bar, square
under a tall steep roof, stands in the court's north-east corner with an outside stair, and the low ducal kitchens on its
south side. The rest of the palace, the town hall with the tower of Philippe le Bon, joins on at the north-west and is
left out, since the museum does not hold it.

Measured: outline from OpenStreetMap (the way named for the museum); all roofs and heights from IGN's open lidar height
model (LiDAR HD), read against the IGN aerial photograph. Seen in photographs (Wikimedia Commons): the east front, and the
columned south end of the west range. The court side was seen only from above. Estimated: the depth of the portico and the
height of its base, and the slope of the stair by the tower.

In the frame `s`, `along` runs east with the south range and `out` south. The west range and the north gallery stand eight
degrees off it and have the frame `w`.
"""


def draw(h):
    s = h.site(96.6, 47.3216, 5.04267)
    w = h.site(104.6, 47.3216, 5.04267)
    part = h.part
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        q = part(ring, base, top, rise, shape)
        q[5] = to
        p.append(q)

    outer = [w.at(-58.2, -21.9), w.at(-58.3, 6.8), w.at(-58.3, 35.1), w.at(-56.7, 37.6), w.at(-43.6, 37.4), w.at(-43, 35.3)]
    outer += [s.at(*q) for q in ((-45.6, 28.2), (11.8, 28.3), (11.8, 18.1), (12.4, 18), (12.2, -23.6), (11.5, -33.9), (-13.7, -34), (-14.5, -24.2))]
    outer.append(outer[0])
    court = [w.at(-43.6, -15.9), w.at(-43, 23)] + [s.at(*q) for q in ((-20.4, 16.6), (-20.2, 6.8), (-6.2, 6.8), (-6.2, 16.7), (-3.4, 16.7), (-3.5, -8.9),
                                                                         (-20.8, -8.4), (-20.3, -18))]
    court.append(court[0])

    # The west range: walls, a steep lower slope, and a long low hip above it.
    p.append(part(w.box(-58.3, -43, -1, 34.2), 0, 14.7))
    p.append(part(w.box(-57.5, -43.7, -1, 34.2), 14.7, 17.2))
    p.append(part(w.box(-56.8, -44.4, -1, 33.8), 17.2, 19.2))
    roof(w.box(-56.6, -44.6, -4, 33.6), 19.2, 22.5, 3.3, 'hipped')
    # Its columned end on the square: a base, four columns before a wall set back, and the pediment.
    p.append(part(w.box(-57, -43.4, 34.2, 37.4), 0, 5.6))
    p.append(part(w.box(-57, -43.4, 34.2, 35.2), 5.6, 14.2))
    for a in (-56.2, -52.2, -48.2, -44.2):
        p.append(part(w.circle(a, 36.6, .55, 12), 5.6, 14.2))
    roof(w.box(-57, -43.4, 33.4, 37.4), 14.2, 18.4, 2.6, 'gabled', 104.6)
    # The corner where it meets the main range of the palace: a roof low and long to the south, short and steep to the north.
    p.append(part(w.box(-58.2, -49.6, -21.9, -0.6), 0, 14.7))
    roof(w.box(-58.2, -49.6, -21.3, -14), 14.7, 27.4, 11.5, 'skillion', 14.6)
    roof(w.box(-58.2, -49.6, -14, -0.8), 14.7, 26.8, 6.6, 'skillion', 194.6)
    p.append(part(w.box(-49.6, -43.6, -15.9, -1), 0, 18.6))
    # The north gallery.
    roof(w.box(-49.6, -17.5, -21.9, -15.9), 0, 14.1, 3.6, 'gabled', 14.6)

    # The south range, along the street.
    roof(s.box(-46.6, 11.8, 16.7, 28.2), 0, 15.8, 3.9, 'hipped')
    # The kitchens under their tall tiled roof, across it.
    roof(s.box(-20.2, -6.2, 6.8, 21), 0, 16.8, 8.2, 'gabled', 96.6)
    # The museum's front range on the east: three storeys, with lower ends.
    roof(s.box(-3.4, 12.3, -23.6, 18), 0, 20.5, 6, 'hipped', 96.6)
    roof(s.box(-13.8, 11.5, -34, -17.5), 0, 17, 5.4, 'hipped')
    p.append(part(s.box(-7, 5.6, -26.7, -12), 11, 18.8))
    p.append(part(s.ring([(-21.5, -25), (-13.8, -24.1), (-13.8, -19.5), (-20.5, -19)]), 0, 12.6))
    # The tour de Bar and the covered stair up its west side.
    roof(s.box(-15.7, -3, -20.6, -9.1), 0, 30, 10, 'hipped')
    roof(s.box(-20.4, -15.7, -19.5, -8.6), 0, 12.5, 10, 'skillion', 276.6)

    # Its mark: the steep roof of the tour de Bar over the long arcaded front.
    mark = ['......#....',
            '.....###...',
            '....#####..',
            '....##.##..',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # From the south-east, with the museum's front on the right and the street side on the left.
    return {'o': [outer, court], 'p': p, 'v': 305, 'g': mark}
