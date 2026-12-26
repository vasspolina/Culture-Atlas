"""San Francisco Opera, in the War Memorial Opera House, 301 Van Ness Avenue.

Plan: OpenStreetMap's outline (way 32865161), which an aerial photograph (Esri World Imagery) agrees with once the lean
of the tall parts is taken off; the roofs are measured on that aerial. The stage tower's 44 m is OpenStreetMap's height
for the building. The other heights are estimated from level photographs of the Van Ness front, scaled by its mapped
width of 49 m ("San Francisco Opera", flickr 16237982834, and "War Memorial Opera House (San Francisco).JPG" on
Wikimedia Commons): the rusticated ground floor 8.5 m, the columns to 17.4 m, the cornice 21 m, the attic 23.3 m, the
metal roof 28.4 m. No photograph of the back was found: the height of the block behind the stage is a guess.

`along` runs north up Van Ness Avenue (bearing 350.8), `out` runs east to the avenue; the axis is at along = -2.6.
"""

OUTLINE = [(33.5, 40.0), (33.9, 38.5), (34.1, 27.3), (33.0, 25.5), (32.3, 24.4), (27.4, 24.3), (26.3, 23.2), (25.5, 21.5), (25.6, -34.1),
           (24.6, -37.7), (20.4, -37.9), (20.5, -40.9), (21.4, -40.9), (21.6, -55.4), (-26.8, -55.4), (-27.3, -40.1), (-26.5, -37.9),
           (-30.0, -38.2), (-30.6, -34.8), (-30.9, 21.4), (-31.8, 22.5), (-33.7, 24.3), (-37.3, 24.2), (-38.7, 27.0), (-39.7, 29.3),
           (-39.8, 36.0), (-39.1, 38.3), (-37.4, 41.2), (-33.0, 41.4), (-31.8, 42.5), (-31.7, 43.9), (-30.8, 44.0), (-28.8, 45.3),
           (-27.3, 48.3), (21.8, 48.3), (23.3, 46.9), (25.6, 45.5), (26.4, 43.2), (27.1, 41.7), (32.0, 41.5)]


def draw(h):
    b, m = 350.8, -2.6
    s = h.site(b, 37.7786, -122.4209)
    part = h.part

    def slope(pts, base, top, down):
        """A roof slope, falling toward the bearing `down` (from `along`)."""
        return [[s.ring(pts)], base, top, top - base, 'skillion', (b + down) % 360, 0]

    front = 48.3
    p = [part(s.ring(OUTLINE[:9] + [(25.6, -30), (-30.7, -30)] + OUTLINE[19:33] + [(-28.8, 45.3), (23.4, 45.3)] + OUTLINE[36:]), 0, 20.0),
         part(s.box(-27.3, 21.8, 45.3, front), 0, 8.5),                       # the ground floor under the loggia
         part(s.box(-27.3, 21.8, 45.3, front), 17.4, 20.0),                   # the entablature over it
         part(s.box(-27.9, 22.4, 24, front + 0.6), 20.0, 21.0),               # the cornice
         part(s.box(-30.9, 25.7, -30, 24), 20.0, 21.0),
         part(s.box(-27.0, 21.6, 20, 46.8), 21.0, 23.3)]                      # the attic
    # The loggia: end walls and eight pairs of columns.
    for i in range(8):
        c = m + (i - 3.5) * 6.45
        for d in (-0.85, 0.85):
            p.append(part(s.circle(c + d, front - 1.0, 0.6, 10), 8.5, 17.4))
    # The arches of the ground floor are left out; the steps run the whole front.
    p.append(part(s.box(-29.5, 24.0, front, front + 3.4), 0, 1.2))
    # The two pavilions at the corners, with their own hipped roofs.
    for sg in (-1, 1):
        a0, a1 = sorted((m + sg * 24.0, m + sg * 36.8))
        c0, c1 = sorted((m + sg * 24.0, m + sg * 35.6))
        p += [part(s.box(a0, a1, 26.0, 40.6), 20.0, 21.0),
              part(s.box(c0, c1, 27.2, 39.4), 21.0, 22.8),
              part(s.box(c0, c1, 27.2, 39.4), 22.8, 26.6, 3.8, 'hipped')]
    # The metal roof: slopes on the front and the two sides, a flat deck behind their ridge.
    w, r, e = 24.0, 16.4, 45.6
    p += [part(s.box(m - w, m + w, -7.5, e), 21.0, 23.3),
          slope([(m - w, e), (m + w, e), (m + r, 37.5), (m - r, 37.5)], 23.3, 28.4, 90),
          slope([(m - w, -7.5), (m - w, e), (m - r, 37.5), (m - r, -7.5)], 23.3, 28.4, 180),
          slope([(m + w, -7.5), (m + w, e), (m + r, 37.5), (m + r, -7.5)], 23.3, 28.4, 0),
          part(s.box(m - r, m + r, -7.5, 37.5), 23.3, 27.6)]
    # The stage tower: stone walls, a steep dark roof cut off flat, two skylights.
    t = 20.8
    p.append(part(s.box(m - t, m + t, -30.0, -7.5), 0, 38.4))
    for i in range(3):
        k = 0.6 + i * 1.3
        p.append(part(s.box(m - t + k, m + t - k, -30.0 + k, -7.5 - k), 38.4 + i * 1.6, 40.0 + i * 1.6))
    for c in (-6.0, 6.0):
        p.append(part(s.box(m + c - 3.4, m + c + 3.4, -25, -12.5), 43.2, 44.0, 0.8, 'hipped'))
    # Behind the stage.
    p += [part(s.ring([(20.4, -30), (20.4, -40.9), (21.4, -40.9), (21.6, -55.4), (-26.8, -55.4), (-27.3, -40.1), (-26.5, -30)]), 0, 19.0),
          part(s.box(-24.5, 19.3, -52.5, -42.5), 19.0, 21.0)]
    # Its mark: the avenue front, arches below, columns above, the roof stepping up.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From across Van Ness Avenue, a little from the south.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 278, 'g': mark}
