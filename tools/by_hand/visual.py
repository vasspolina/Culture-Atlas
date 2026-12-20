"""VISUAL Centre for Contemporary Art and the George Bernard Shaw Theatre, Carlow (Terry Pawson Architects, competition
2004, opened 2009).

One building in the grounds of St Patrick's College: boxes of different sizes clad in opaque glass on a concrete plinth,
the main gallery as the tallest box in the middle, smaller galleries and the theatre round it. From Helene Binet's
photographs published with the project (Dezeen, 29 Sep 2009): the south front from the college drive (a low box to the
west, the tall gallery box behind, a higher box to the east lifted over the entrance), the entrance corner from the
steps, the east side seen from above (the tall box's long side, the cathedral tower behind it) and the long front at
night. Published: the main gallery 29 x 16 m inside with a ceiling of 11 m (VISUAL) or 12 m (the architects); three
storeys; 3,726 m2 gross floor area. Estimated from the photographs: the tall box at 17 m, the higher entrance box at
13.5 m, the other boxes at 10 to 11 m, the cantilever over the entrance lifted 4.5 m. The footprint is OpenStreetMap's
(way 279225986, "George Bernard Shaw Theatre"), which fits the photographs; the gallery's own node lies inside it.

`along` runs north-north-west (bearing 339.5) up the west side from the south-west corner; `out` runs east across the
building. The south front is at along = 0 (its eastern half projects to along = -3.5), the east side at out = 42.
"""


def draw(h):
    s = h.site(339.5, 52.8379529, -6.9281231)
    part = h.part
    p = []
    # The low west box on the south front, and the band of smaller galleries running north up the west side.
    p.append(part(s.box(0, 14, 0, 23.5), 0, 11.0))
    p.append(part(s.box(14, 43, 0, 8), 0, 10.0))
    # The east band: the long low box seen from the road, from the entrance box north to the north end.
    p.append(part(s.box(18, 36, 25, 42), 0, 10.0))
    p.append(part(s.box(36, 48, 31.5, 45), 0, 10.5))
    # The north end (the theatre's back of house) and the court-side fill between the boxes.
    p.append(part(s.box(41, 50.5, 14, 31.5), 0, 11.0))
    p.append(part(s.box(14, 41, 8, 25), 0, 9.0))
    # The entrance box at the south-east corner: higher than the rest, lifted over the entrance on the south front.
    p.append(part(s.box(6, 18, 23.5, 42), 0, 13.5))
    p.append(part(s.box(-3.5, 6, 23.5, 42), 4.5, 13.5))
    p.append(part(s.box(1, 6, 26, 40), 0, 4.5))
    # The concrete terrace and steps before the entrance.
    p.append(part(s.box(-3.5, 1, 24, 41), 0, 1.0))
    # The main gallery: the tallest box, its long side running north-south in the middle.
    p.append(part(s.box(9, 41, 7, 26), 0, 17.0))
    w = [(0, 0), (42.8, -0.3), (43, 14.3), (50.5, 14.2), (50.6, 31.5), (47.8, 31.5), (47.9, 45.1), (36.2, 45.1),
         (36.1, 41.6), (4.5, 41.8), (-3.4, 42.3), (-3.5, 30.1), (-3.6, 23.6), (0.2, 23.5)]
    # Its mark: the south front, the low box, the tall gallery behind and the entrance box lifted over its doorway.
    mark = ['..#####....',
            '..#####....',
            '..#########',
            '###########',
            '###########',
            '###########',
            '#######....',
            '#######....']
    # Seen from the college drive to the south, looking north-north-west at the front and the entrance corner.
    return {'o': [s.ring(w)], 'p': p, 'v': 340, 'g': mark}
