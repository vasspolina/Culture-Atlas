"""National Gallery of Art, Washington: West Building (John Russell Pope, 1941) and East Building (I. M. Pei, 1978).

The mapped file (tools/by_hand/mapped/national-gallery-of-art.json) covers the West Building only, and covers it well:
16 parts, the long wings at 22 to 27 m, the central block at 30 m and the rotunda's dome to 41.3 m, 240 m from end to
end, which is the published length (about 780 ft). Those parts are kept as they are. Added by hand: the East Building
across 4th Street, and the glass pyramids in the plaza between the two.

The East Building's plan is taken from OpenStreetMap's own outline and building parts for it (way 66418590 and its
parts, read through Overpass on 18 Dec 2026), corner by corner: Pei's trapezoid cut by a diagonal into an isosceles
triangle to the north (the galleries, its base on 4th Street, a parallelogram tower on each of its three corners) and a
right triangle to the south (the study centre), which ends on 4th Street in the knife-edge corner. Heights: the towers
and the study centre 33 m as mapped there (the published figure is about 107 ft, 32.6 m); the hall between the towers
18 m as mapped; the recessed entrance front and the north front bridge the towers above 9.5 m as mapped. Estimated
here: the glazed space-frame roof over the hall (to 24 m), and the pyramids' sizes (the largest 7 m square and 3.6 m
high); their place is the mapped bounds of the "Glass Pyramids" (relation 12354602). One photograph was looked at (Wikimedia
Commons, "National Gallery of Art - East Building.JPG": tall blank towers, a recessed front bridged between them); the
rest of the massing is from the mapped parts.

`along` runs east from the rotunda, down the long axis both buildings share; `out` runs south, to the Mall. The West
Building lies from along = -121 to 120, the pyramids at along = 169, the East Building from along = 232 to 350.
"""

EAST_OUTLINE = [(-77.016302, 38.891278), (-77.016154, 38.89124), (-77.015871, 38.891325), (-77.015861, 38.89094),
                (-77.016112, 38.891011), (-77.016112, 38.890936), (-77.016376, 38.890934), (-77.016527, 38.890931),
                (-77.016982, 38.890928), (-77.017214, 38.890931), (-77.017214, 38.890934), (-77.016917, 38.891015),
                (-77.016917, 38.8911), (-77.017212, 38.891018), (-77.017213, 38.891093), (-77.017215, 38.891164),
                (-77.017216, 38.891187), (-77.017218, 38.891349), (-77.017222, 38.891512), (-77.017224, 38.891594),
                (-77.017222, 38.89168), (-77.016923, 38.891602), (-77.016475, 38.891484), (-77.01632, 38.891444),
                (-77.016305, 38.89144), (-77.016008, 38.891363)]

# The East Building's parts: (corners, base m, top m).
EAST = [
    # The three towers on the corners of the gallery triangle: north-west, south-west (both on 4th Street), and east.
    ([(-77.017222, 38.89168), (-77.017224, 38.891594), (-77.017222, 38.891512), (-77.017091, 38.891478),
      (-77.01692, 38.891434), (-77.016922, 38.891518), (-77.016923, 38.891602)], 0, 33),
    ([(-77.017216, 38.891187), (-77.017085, 38.891224), (-77.01692, 38.891272), (-77.016917, 38.8911),
      (-77.017212, 38.891018), (-77.017213, 38.891093), (-77.017215, 38.891164)], 0, 33),
    ([(-77.016601, 38.891356), (-77.016462, 38.891395), (-77.016305, 38.89144), (-77.016008, 38.891363),
      (-77.016302, 38.891278)], 0, 33),
    # The hall between them.
    ([(-77.016462, 38.891395), (-77.016601, 38.891356), (-77.016302, 38.891278), (-77.016154, 38.89124),
      (-77.016917, 38.891015), (-77.016917, 38.8911), (-77.01692, 38.891272), (-77.017085, 38.891224),
      (-77.01709, 38.89135), (-77.017091, 38.891478), (-77.01692, 38.891434), (-77.016922, 38.891518)], 0, 18),
    # The entrance front on 4th Street, recessed under a bridge between the two west towers; the same on the north side.
    ([(-77.017085, 38.891224), (-77.017216, 38.891187), (-77.017218, 38.891349), (-77.017222, 38.891512),
      (-77.017091, 38.891478), (-77.01709, 38.89135)], 9.5, 18),
    ([(-77.016462, 38.891395), (-77.016922, 38.891518), (-77.016923, 38.891602), (-77.016475, 38.891484),
      (-77.01632, 38.891444), (-77.016305, 38.89144)], 9.5, 18),
    # The study centre: the right triangle to the south, from the knife edge on 4th Street to 3rd Street.
    ([(-77.017214, 38.890934), (-77.016917, 38.891015), (-77.016154, 38.89124), (-77.015871, 38.891325),
      (-77.015861, 38.89094), (-77.016112, 38.891011), (-77.016114, 38.891173), (-77.016335, 38.891109),
      (-77.016336, 38.89099), (-77.016527, 38.890931), (-77.016503, 38.89106), (-77.016982, 38.890928),
      (-77.017214, 38.890931)], 0, 33),
    ([(-77.016527, 38.890931), (-77.016336, 38.89099), (-77.016335, 38.891109), (-77.016114, 38.891173),
      (-77.016112, 38.891011), (-77.016112, 38.890936), (-77.016247, 38.890975), (-77.016376, 38.890934)], 0, 30),
    ([(-77.016112, 38.890936), (-77.016247, 38.890975), (-77.016376, 38.890934)], 0, 33),
    ([(-77.016982, 38.890928), (-77.016503, 38.89106), (-77.016527, 38.890931)], 28, 30),
]


def draw(h):
    s = h.site(90, 38.891318, -77.019907)      # the middle of the rotunda
    part = h.part

    def ring(pts):
        r = [[lon, lat] for lon, lat in pts]
        return r + [r[0]]
    # The West Building, as mapped.
    p = [list(q) for q in h.mapped['p']]
    # The East Building.
    for pts, base, top in EAST:
        p.append(part(ring(pts), base, top))
    # The glass roof over the hall: a space frame of glass tetrahedra, drawn as one low peak.
    p.append(part(ring([(-77.01690, 38.89113), (-77.01690, 38.89150), (-77.01635, 38.89132)]), 18, 24, 6, 'pyramidal'))
    # The pyramids in the plaza: one large, and smaller ones stepping away from it.
    def pyramid(a, o, half, height):
        p.append(part(s.box(a - half, a + half, o - half, o + half), 0, height, height, 'pyramidal'))
    pyramid(172.5, -1.5, 3.5, 3.6)
    pyramid(165.5, 2.5, 2.2, 2.3)
    pyramid(164.5, -3.5, 1.8, 1.9)
    pyramid(177.5, 3.5, 1.5, 1.6)
    pyramid(168.5, -5.0, 1.3, 1.4)
    pyramid(161.5, 0.0, 1.2, 1.3)
    # Its mark: the West Building's dome over the portico and long wings, and an East Building tower beside it.
    mark = ['...###.....',
            '..#####....',
            '..#####...#',
            '########..#',
            '#.#.#.##.##',
            '########.##']
    # Seen from the Mall: the camera looks north, a little east, at the south portico, the East Building to the right.
    return {'o': h.mapped['o'] + [ring(EAST_OUTLINE)], 'p': p, 'v': 10, 'g': mark}
