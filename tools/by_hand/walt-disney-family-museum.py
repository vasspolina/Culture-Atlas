"""The Walt Disney Family Museum, 104 Montgomery Street, in a brick barracks on the Presidio's Main Post.

Plan: OpenStreetMap's outline (way 288340246), a U behind a long front, with the court between the two rear wings filled
by a flat-roofed addition; the ridges, the addition and its notch are measured on an aerial photograph (Esri World
Imagery). Heights are estimated from three photographs of the parade-ground front (flickr 4163490681, seen straight on,
5620903632 and 4180604724), scaled by the front's mapped 47 m: the eaves about 9.6 m, the ridge 14 m, the porch roof
5.6 m. OpenStreetMap gives 12 m for the whole. No photograph of the back was found: the addition's 10.6 m is a guess.

`along` runs up Montgomery Street (bearing 31.4); `out` runs east-south-east, to the street and the parade ground.
"""


def draw(h):
    s = h.site(31.4, 37.8014, -122.4588)
    part = h.part
    eave, top = 9.6, 14.0
    mid = 1.65
    outline = s.ring([(23.3, -11.0), (23.3, -0.3), (21.9, -0.3), (21.9, 8.7), (25.3, 8.7), (25.3, 24.6), (24.2, 24.6), (24.2, 27.2),
                      (-21.3, 27.2), (-21.3, 24.6), (-22.0, 24.6), (-22.0, 8.8), (-19.0, 8.8), (-19.0, -0.2), (-20.4, -0.2),
                      (-20.4, -11.0), (-7.8, -11.0), (-7.8, -9.2), (11.0, -9.2), (11.0, -11.0)])
    # The front range: two end pavilions standing a little forward of the middle, one long hipped roof.
    p = [part(s.box(-22.0, 25.3, 8.8, 23.8), 0, eave),
         part(s.box(-22.0, -8.5, 23.8, 24.6), 0, eave),
         part(s.box(11.8, 25.3, 23.8, 24.6), 0, eave),
         part(s.box(-22.7, 26.0, 8.1, 25.0), eave, top, top - eave, 'hipped')]
    # The two rear wings, their roofs running into it.
    for a0, a1, b0, b1 in ((-20.4, -7.8, -19.0, -7.8), (11.0, 23.3, 11.0, 21.9)):
        p += [part(s.box(a0, a1, -11.0, -0.2), 0, eave),
              part(s.box(b0, b1, -0.2, 8.8), 0, eave),
              part(s.box(a0 - 0.5, a1 + 0.5, -11.6, 17.0), eave, 13.2, 3.6, 'hipped')]
    # The addition in the court, and the small flat roof set into the slope beside it.
    p += [part(s.ring([(-7.8, -9.2), (11.0, -9.2), (11.0, 8.8), (-1.5, 8.8), (-1.5, 1.5), (-7.8, 1.5)]), 0, 10.6),
          part(s.box(-9.5, -5.0, 7.0, 16.5), 0, 12.4)]
    # Four dormers over the street, each under a hipped roof of its own, and one at the south end.
    for a in (-14.1, -3.4, 7.0, 18.0):
        p += [part(s.box(a - 1.9, a + 1.9, 17.0, 22.6), eave, 12.2),
              part(s.box(a - 2.6, a + 2.6, 16.0, 23.3), 12.2, 13.8, 1.6, 'hipped')]
    p += [part(s.box(-20.4, -14.0, 14.6, 18.4), eave, 12.2),
          part(s.box(-21.1, -13.0, 13.9, 19.1), 12.2, 13.8, 1.6, 'hipped')]
    # The fire wall that divides the roof in the middle, stepping down the slope, and two chimneys.
    for o0, o1, z in ((15.5, 18.0, 14.6), (18.0, 20.4, 13.4), (20.4, 22.8, 12.1), (22.8, 25.0, 10.8)):
        p.append(part(s.box(mid - 0.3, mid + 0.3, o0, o1), 8.8, z))
    for a in (-7.6, 11.1):
        p.append(part(s.box(a - 0.5, a + 0.5, 15.2, 16.4), 12.5, 15.0))
    # The porch along the whole front: floor, posts, roof.
    p += [part(s.box(-21.3, 24.2, 23.8, 27.2), 0, 1.2),
          part(s.box(-21.8, 24.7, 23.8, 27.6), 4.7, 5.6)]
    for i in range(14):
        a = -21.0 + i * 44.9 / 13
        p.append(part(s.box(a - 0.15, a + 0.15, 26.8, 27.1), 1.2, 4.7))
    p.append(part(s.box(mid - 3.2, mid + 3.2, 27.2, 29.4), 0, 0.7))          # the steps to the two doors
    # Its mark: the long red roof with its dormers, the windows, the porch on its posts.
    mark = ['.....#.....',
            '..#######..',
            '.#.##.##.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the lawn across the street, a little from the south, as in the photographs.
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
