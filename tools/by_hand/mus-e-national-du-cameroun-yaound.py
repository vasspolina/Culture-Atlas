"""Musée National du Cameroun, Yaoundé: the former colonial and presidential palace (1930, the date on its attic), in the
Centre Administratif.

There is no mapped file for this record, and its pin (3.866, 11.515) is rounded: the building stands about 620 m to
the south-southeast, at 3.86043, 11.51567, where OpenStreetMap maps it (way 188279621, "Musée National", wikidata
Q16335742, whose own coordinates agree). That mapped outline covers only part of the building, so the plan here is
traced from Esri World Imagery tiles at zoom 19 (about 0.3 m a pixel), which show one long range running northwest to
southeast: a middle section about 51 m long between two end sections about 39 m long each, set back about 9 m; each
with a flat grey arcaded gallery along its northeast front and a tiled hipped roof behind; a square tiled pavilion
about 14 m wide that stands 12 m out from the middle gallery; and a smaller tiled block in front of the southeast
junction. The pavilion is the side the building is known from (Wikimedia Commons, "Musée National du Cameroun 03.JPG",
seen from the forecourt, and "Images musée national.jpg", at night from the left): two arcaded storeys on a raised
floor with a stair, a balustrade, and the attic marked "1930"; the galleries behind it have the same two arcaded
storeys, and their tiled roofs show above the balustrade. All plan figures are measured from the imagery; every
height is estimated from the forecourt photograph, scaled by the pavilion's width (galleries about 12.8 m, ridges
about 15.5 m, the pavilion's parapet 14.5 m, the attic 16.3 m). The far ends of the range are not in any photograph
seen; they are drawn as the imagery shows them, with the same section as the middle.
`along` runs with the front, from the northwest end to the southeast (bearing 131); `out` runs square to it, away from
the forecourt (northeast is negative); the origin is the middle of the front of the middle section's main block, behind
its gallery.
"""


def draw(h):
    s = h.site(131, 3.860429, 11.515670)
    part = h.part
    p = []
    # The middle section: the arcaded gallery along the front and the hipped-roofed block behind it.
    p.append(part(s.box(-25, 26, -6.3, 0), 0, 12.8))
    p.append(part(s.box(-25, 26, 0, 18), 0, 15.5, 3.0, 'hipped'))
    # The two end sections, set back, the same section deeper.
    for a0, a1 in ((-65, -25), (26, 65)):
        p.append(part(s.box(a0, a1, 2.8, 9), 0, 12.8))
        p.append(part(s.box(a0, a1, 9, 27), 0, 15.5, 3.0, 'hipped'))
    # The pavilion: two arcaded storeys to a balustraded parapet, a low tiled roof inside it, the "1930" attic on the front.
    p.append(part(s.box(-6, 8, -18.3, -6.3), 0, 14.5))
    p.append(part(s.box(-5, 7, -17.3, -7.3), 14.5, 15.3, 0.8, 'hipped'))
    p.append(part(s.box(-2.5, 4.5, -18.3, -16.9), 14.5, 16.3))
    # The stair up to the raised floor of the pavilion's arcade.
    p.append(part(s.box(-3, 5, -22.0, -18.3), 0, 1.2))
    # The smaller tiled block in front of the southeast junction.
    p.append(part(s.box(29, 39, -6, 2.8), 0, 12.5, 2.0, 'hipped'))
    outline = [(-65, 2.8), (-25, 2.8), (-25, -6.3), (-6, -6.3), (-6, -18.3), (-3, -18.3), (-3, -22), (5, -22), (5, -18.3),
               (8, -18.3), (8, -6.3), (26, -6.3), (26, 2.8), (29, 2.8), (29, -6), (39, -6), (39, 2.8), (65, 2.8),
               (65, 27), (26, 27), (26, 18), (-25, 18), (-25, 27), (-65, 27)]
    # Its mark: the pavilion from the forecourt, the attic over the parapet, the upper storey, the arcade.
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt to the northeast: the camera looks southwest at the pavilion.
    return {'o': [s.ring(outline)], 'p': p, 'v': 221, 'g': mark}
