"""MOCA Taipei, 39 Chang'an West Road: the former Kensei (Jiancheng) Elementary School of 1921, Taipei City Hall
from 1945 to 1994, the Museum of Contemporary Art since 2001 (Taipei City Government architects, 1919-1921).

The front range only: OpenStreetMap maps the two old classroom wings that run north from its ends as separate school
buildings (Jiancheng Junior High, 13 m), and the map draws those. From photographs on Wikimedia Commons ("MOCA
Taipei.jpg", "台北當代藝術館建築.jpg", "臺北市政府舊址（原建成小學校）20190212.jpg", "臺北市政府舊廈主體.jpg",
"Kensei Elementary School.jpg", 1940s) and Esri imagery: a symmetrical two-storey red-brick range on Chang'an West
Road; a deeper central block under a hipped roof with a glazed clerestory along its ridge, a square domed lantern on
it and a taller bell tower behind; a white arched porte-cochere in the middle of the front; long lower wings and an end
pavilion at each end, each under its own hipped roof. The plan (126 m by 23 m, the central block 41.5 m by 21.6 m)
is OpenStreetMap's outline, which fits the imagery. Every height is estimated from the photographs (storeys of about
4.5 m on a 1 m plinth): central eaves 11.5 m, ridge 17 m, lantern 21.5 m, bell tower 24 m; wing eaves 10.5 m.
The bell tower's place (behind the lantern, on the rear of the central block) is read from the oblique view.
`along` runs east-southeast along Chang'an West Road (bearing 104.5); `out` runs toward the road (south-southwest);
the front of the central block is at out = 10.5.
"""


def draw(h):
    s = h.site(104.5)
    part = h.part
    p = []
    # The end pavilions, west and east, each under a hipped roof.
    p.append(part(s.box(-62.5, -48.0, -12.2, 11.2), 0, 15.0, 4.0, 'hipped'))
    p.append(part(s.box(47.0, 63.3, -12.0, 10.5), 0, 15.0, 4.0, 'hipped'))
    # The wings between them and the central block.
    p.append(part(s.box(-48.0, -20.7, -5.0, 7.6), 0, 14.0, 3.5, 'hipped'))
    p.append(part(s.box(20.7, 47.0, -5.0, 7.6), 0, 14.0, 3.5, 'hipped'))
    # The central block, deeper than the wings on both sides.
    p.append(part(s.box(-20.7, 20.8, -11.1, 10.5), 0, 17.0, 5.5, 'hipped'))
    # The clerestory along its ridge.
    p.append(part(s.box(-5.0, 5.0, -4.0, 4.0), 14.0, 18.0, 1.0, 'hipped'))
    # The lantern on it: a square drum and a small dome.
    p.append(part(s.box(-1.8, 1.8, -1.8, 1.8), 18.0, 21.5, 1.5, 'dome'))
    # The bell tower behind, on the rear of the block: a square shaft, an open belfry and a dome.
    p.append(part(s.box(-2.2, 2.2, -11.0, -6.6), 13.0, 21.0))
    p.append(part(s.box(-1.9, 1.9, -10.7, -6.9), 21.0, 24.0, 1.6, 'dome'))
    # The white porte-cochere in the middle of the front, with its balcony.
    p.append(part(s.box(-5.5, 5.5, 10.5, 15.0), 0, 6.5))
    return {'o': OUTLINE(s),
            'p': p, 'v': 14.5,
            'g': ['.....#.....',
                  '....###....',
                  '....###....',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '####...####',
                  '####...####']}


def OUTLINE(s):
    pts = [(-62.5, -12.2), (-46.8, -12.3), (-46.8, -4.9), (-20.7, -5.0), (-20.7, -11.1), (20.8, -11.1), (20.8, -5.0),
           (47.0, -5.0), (47.0, -11.9), (63.3, -12.0), (63.2, 10.5), (49.7, 10.5), (49.7, 7.6), (20.8, 7.6), (20.8, 10.5),
           (-20.6, 10.5), (-20.6, 7.6), (-49.0, 7.7), (-49.1, 11.2), (-62.5, 11.2)]
    return [s.ring(pts)]
