"""Egyptian Museum, Tahrir Square, Cairo (Marcel Dourgnon, 1897 to 1902).

OpenStreetMap outlines the building well (way 10873198: a front range about 125 m long, a rear block 80 m wide and
93 m deep behind it), and its parts give a 16 m block, a gabled hall and a dome. The satellite view (Esri World Imagery)
and the ground-floor plan on Wikimedia Commons (MuseuCairePB.jpg) agree with that outline, so it is kept, written out
here in metres. On it, from photographs on Wikimedia Commons (the main facade from the garden, the east end from Mariette
Pasha Street, the rear block from the north-east, the dome over the roofs from Tahrir Square): the front range of two
storeys with the tall entrance pavilion and its arched portal in the middle; the low ribbed dome behind it, over the
entrance hall; the two end pavilions, taller, with their lower bays stepping forward to the street; behind, the long
central atrium under its glazed ridge roof, flanked by the galleries with their rows of roof lanterns.

Published: the outline (OpenStreetMap, matching the satellite view and the plan), OpenStreetMap's height of 16 m, and
one published maximum height of 22 m (which part it refers to is not stated). Estimated from the photographs and the
satellite view: cornice of the front range 16.5 m, rear block 15.5 m, entrance pavilion 22.5 m, end pavilions 21.5 m,
dome 19.5 m across, top 28 m, atrium ridge 21 m, the lanterns and their sizes.

`along` runs east along the main facade; `out` runs south, towards the garden and Tahrir Square. The main facade stands
at out = 74, the rear (north) wall at out = -48; the axis of the entrance, dome and atrium is along = 0.
"""

OUTLINE = [(-63.4, 45.4), (-63.4, 68.5), (-61.4, 68.5), (-61.4, 78.6), (-45.5, 78.6), (-45.5, 73.7), (-12.5, 73.7),
           (-12.5, 74.5), (10.7, 74.5), (10.7, 73.5), (44.3, 73.5), (44.3, 77.6), (61.9, 77.6), (61.8, 45.0),
           (40.2, 45.0), (40.1, -47.5), (29.5, -47.5), (29.5, -44.5), (14.1, -44.5), (14.1, -49.5), (7.1, -49.5),
           (7.1, -51.1), (-7.3, -51.1), (-7.3, -49.6), (-14.5, -49.6), (-14.5, -44.2), (-28.8, -44.2), (-28.8, -47.6),
           (-40.4, -47.5), (-40.3, 45.4)]


def draw(h):
    s = h.site(90, 30.04797, 31.23361)
    part = h.part
    p = []
    # The front range, two storeys, from the end pavilions to the main facade.
    p.append(part(s.box(-45.5, 44.3, 45, 74), 0, 16.5))
    # The end pavilions: the taller body set back, and the lower bay stepping forward to the street.
    for a0, a1 in ((-63.4, -40.5), (40.2, 61.9)):
        p.append(part(s.box(a0, a1, 45, 68.5), 0, 21.5))
    for a0, a1 in ((-61.4, -45.5), (44.3, 61.4)):
        p.append(part(s.box(a0, a1, 68.5, 78.3), 0, 16.5))
    # The entrance pavilion with the arched portal, standing above the range with its attic.
    p.append(part(s.box(-12, 12, 65, 74), 0, 21.0))
    p.append(part(s.box(-12.5, 12.5, 66, 75), 21.0, 22.5))
    # The dome over the entrance hall, on a low drum.
    p.append(part(s.circle(0, 59, 10.5), 16.5, 19.0))
    p.append(part(s.circle(0, 59, 9.75), 19.0, 28.0, 9.0, 'dome'))
    # The rear block: the galleries on either side of the atrium, and the north range with its small apse.
    p.append(part(s.box(-40.3, -10.5, -47.5, 45), 0, 15.5))
    p.append(part(s.box(10.5, 40.2, -47.5, 45), 0, 15.5))
    p.append(part(s.box(-10.5, 10.5, -49.5, -38), 0, 15.5))
    p.append(part(s.box(-7.2, 7.1, -51.1, -49.5), 0, 15.5))
    # The atrium under its glazed ridge roof, running north from the dome.
    p.append(part(s.box(-10.5, 10.5, -38, 49), 0, 21.0, 4.0, 'gabled'))
    # The lanterns over the galleries: eight broad ones beside the atrium, seven small ones by the outer walls.
    for side in (-1, 1):
        for i in range(8):
            o = -35 + i * 10
            a = sorted((side * 12.5, side * 27.5))
            p.append(part(s.box(a[0], a[1], o, o + 7.5), 15.5, 18.5, 1.5, 'hipped'))
        for i in range(7):
            o = -33 + i * 11.5
            a = sorted((side * 30, side * 37))
            p.append(part(s.box(a[0], a[1], o, o + 7), 15.5, 19.0, 2.0, 'pyramidal'))
        # and the skylights over the front range's halls
        a = sorted((side * 14, side * 26))
        p.append(part(s.box(a[0], a[1], 51, 64), 16.5, 18.5, 1.5, 'hipped'))
        a = sorted((side * 29.5, side * 36))
        p.append(part(s.box(a[0], a[1], 51, 64), 16.5, 18.0, 1.0, 'hipped'))
    # Its mark: the long two-storey front, the tall pavilion with its arched portal, the dome behind.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden, looking north at the main facade.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 0, 'g': mark}
