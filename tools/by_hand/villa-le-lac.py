"""Villa Le Lac ("Une petite maison"), Route de Lavaux 21, Corseaux (Le Corbusier and Pierre Jeanneret, 1923-24;
altered by Le Corbusier in 1931 and 1951).

From the photographs in Wikimedia Commons' category "Villa le Lac, Corseaux" (the road front "CorbuVevey 6361.jpg",
the east end from the garden "Corbu 4113.jpg", the lakeside corner "Le-Corbusier-petit-maison-esterno-03.JPG", the
entrance "Cors01.jpg" and "Cors02.jpg") and the English and French Wikipedia articles. Published: a single storey
house about 4 m by 16 m, its long side along the lake, with an 11 m ribbon window on the south front and a roof
terrace; in 1931 a raised guest room (the "fruitiere") was added at the northwest corner and the north and west fronts
were clad in galvanised steel. OpenStreetMap's outline (way 202071515, named for the villa, the record's pin inside
it) is 21.9 m by 4.7 m and is kept as the outline. Estimated from the photographs: the main roof at about 2.9 m with
a thin roof slab to 3.2 m that runs on past the east wall as a canopy on two thin columns; the guest room's box at
the west end rising to about 5.3 m; the chimney near the middle of the road front to about 5 m; the round steel-clad
bulge beside the entrance. Not drawn: the walled garden, the lake wall and the roadside wall.
`along` runs east-southeast with the lake, from the outline's west corner on the road side; `out` runs towards the
lake, from the road front (out = 0) to the lake front (out = 4.7).
"""


def draw(h):
    s = h.site(100.6, 46.4684403, 6.8292727)
    part = h.part
    p = []
    # The long low house, walls to the roof at about 2.9 m, stopping short of the east end's canopy.
    p.append(part(s.box(0, 20.8, 0, 4.7), 0, 2.9))
    # The thin roof slab, carried on past the east wall as a canopy over the garden door.
    p.append(part(s.box(0, 21.9, 0, 4.7), 2.9, 3.2))
    # The two thin white columns under the canopy's free corners.
    for o in (0.2, 4.5):
        p.append(part(s.box(21.6, 21.8, o - 0.1, o + 0.1), 0, 2.9))
    # The roof terrace's low edge and the light rail frame over its east half.
    p.append(part(s.box(13.0, 21.9, 0, 0.15), 3.2, 3.5))
    p.append(part(s.box(13.0, 21.9, 4.55, 4.7), 3.2, 3.5))
    p.append(part(s.box(21.75, 21.9, 0, 4.7), 3.2, 3.5))
    p.append(part(s.box(13.0, 13.1, 0.1, 0.2), 3.5, 4.4))
    p.append(part(s.box(13.0, 13.1, 4.5, 4.6), 3.5, 4.4))
    p.append(part(s.box(21.8, 21.9, 0.1, 0.2), 3.5, 4.4))
    p.append(part(s.box(21.8, 21.9, 4.5, 4.6), 3.5, 4.4))
    p.append(part(s.box(13.0, 21.9, 0.1, 0.2), 4.3, 4.4))
    p.append(part(s.box(13.0, 21.9, 4.5, 4.6), 4.3, 4.4))
    # The 1931 guest room: a steel-clad box at the northwest corner standing above the roof.
    p.append(part(s.box(0, 5.0, 0, 4.0), 0, 5.3))
    p.append(part(s.box(-0.1, 5.1, -0.1, 4.1), 5.3, 5.45))
    # The chimney near the middle of the road front, with its cap.
    p.append(part(s.box(9.0, 9.6, 0.4, 1.0), 3.2, 4.8))
    p.append(part(s.circle(9.3, 0.7, 0.35, 12), 4.8, 5.1))
    # The round steel-clad bulge beside the entrance on the road front.
    p.append(part(s.arc(12.6, 0, 0, 0.9, 180, 360, 12), 0, 2.9))
    o = s.ring([(0, 0), (21.9, 0), (21.9, 4.7), (0, 4.7)])
    # Its mark: the lake front, the long low bar with its ribbon window, the guest room's box standing up at the west end
    # on the left, the canopy column at the east end on the right.
    mark = ['...........',
            '###........',
            '###........',
            '###########',
            '#.........#',
            '#.........#',
            '#########.#',
            '#########.#']
    # Seen from the lake: the camera looks north-northeast at the south front.
    return {'o': [o], 'p': p, 'v': 10, 'g': mark}
