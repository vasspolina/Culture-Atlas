"""The Metropolitan Museum of Art, 1000 Fifth Avenue, New York (Vaux and Mould, 1880; Richard Morris Hunt's Great Hall
and Fifth Avenue front, 1902; wings by McKim, Mead and White, 1911 to 1926; park-side wings by Roche Dinkeloo, 1975 to
1991).

OpenStreetMap maps the museum as one outline at one height, 26.8 m, and that outline is right: it is kept here as the
ground. The massing on it is read from an aerial photograph (Esri World Imagery) laid over the outline, and from views
of the Fifth Avenue front (Wikimedia Commons, "Metropolitan Museum of Art (The Met) - Central Park, NYC.jpg" and a
view of the north end pavilion from the steps). Published: the outline, and 26.8 m, used for the ridge of the Great
Hall. Estimated from the photographs: every other height (the Great Hall's cornice at 21 m and attic at 24.5 m, taken
from the front's mapped width of 61 m; the wings at 17 to 19 m; the glass wings at 17 to 18 m; the Lehman pyramid
at 18 m).

`along` runs up Fifth Avenue, from 80th Street towards 84th; `out` runs towards the avenue (east-south-east), so the
park is at negative `out`. The Great Hall's front is at out = 71.3, between along = -34 and 27; the building runs
from along = -155 to 150 and from out = -110 (the Lehman Wing) to 80 (the end pavilions).
"""


def draw(h):
    s = h.site(28.9, 40.77944, -73.963382)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The Great Hall: the tall middle of the Fifth Avenue front, its attic and its roof.
    block(-34, 27, 33, 69.3, 21.0)
    block(-34, 27, 33, 69.3, 24.5, base=21.0)
    block(-31, 24, 36, 66.5, 26.8, 2.3, 'hipped', base=24.5)
    # The four piers of paired columns that stand out from it, each carrying its block of attic above the cornice.
    for a in (-29.5, -13.5, 6.5, 22.5):
        block(a - 3.6, a + 3.6, 69.3, 71.3, 21.0, base=4.0)
        block(a - 3.0, a + 3.0, 68.3, 71.3, 25.6, base=21.0)
    # The steps down to the avenue.
    block(-34, 27, 69.3, 71.3, 4.0)
    block(-24, 17, 71.3, 76.5, 4.0)
    block(-27, 20, 76.5, 80.0, 2.6)
    block(-30, 23, 80.0, 83.5, 1.2)
    # The long wings either side, lower, and the two end pavilions that step forward to the avenue.
    block(-91, -34, 46, 68.1, 19.0, 2.0, 'hipped')
    block(27, 85.4, 46, 68.1, 19.0, 2.0, 'hipped')
    block(-155, -91.6, 33, 79.9, 22.0, 3.0, 'hipped')
    block(85.4, 150, 33, 79.9, 22.0, 3.0, 'hipped')
    # Behind the Great Hall: the block of the grand staircase.
    block(-55, 42, 3, 33, 22.0)
    # The old museum in the middle: four ranges round two courts, and the first hall of 1880 across them.
    block(-48, 48, -60, -46, 21.0, 4.0, 'hipped')
    block(-48, 48, -12, 3, 21.0, 4.0, 'hipped')
    block(-48, -34, -46, -12, 21.0, 4.0, 'hipped')
    block(34, 48, -46, -12, 21.0, 4.0, 'hipped')
    block(-34, 34, -46, -12, 12.0)
    block(-12, 8, -46, -12, 23.0, 4.0, 'gabled')
    # The blocks that fill in between the old museum and the wings.
    block(48, 97, -28, 46, 16.0)
    block(-95, -48, -50, 46, 16.0)
    # The park front: a sloping glass skin from end to end, drawn as three steps, with the two glazed courts
    # (Petrie to the south, Engelhard to the north) behind it.
    for o0, o1, top in ((-68.1, -65.5, 8.0), (-65.5, -63, 11.5), (-63, -60, 15.0)):
        block(-91, -20, o0, o1, top)
        block(14, 85, o0, o1, top)
    block(-91, -48, -60, -50, 16.0)
    block(48, 85, -60, -28, 16.0)
    # The corner wings on the park: the Wallace Wing (south, with the roof garden) and the American Wing (north).
    block(-144, -91, -90, -34.7, 18.0)
    block(85, 138, -90.8, -32.5, 18.0)
    # The two glass halls at the ends: the Sackler Wing, where the Temple of Dendur stands (north), and the
    # Rockefeller Wing (south). Each ends in a glass wall that leans back, drawn as steps.
    block(97, 139, -32.5, 33, 17.0)
    block(-144, -95, -34.7, 33, 17.0)
    for i, top in enumerate((13.5, 10.0, 6.5, 3.0)):
        a = 139 + i * 2.75
        block(a, a + 2.75, -32.5, 33, top)
        a = -144 - i * 2.75
        block(a - 2.75, a, -34.7, 33, top)
    # The Lehman Wing in the middle of the park side: a low stone base cut on the diagonal, and its glass pyramid.
    base = [(-19, -68.1), (-21.8, -75.9), (-31.8, -75.8), (-31.7, -86.3), (-8.2, -109.7), (2.9, -109.7), (26.4, -86.2),
            (26.3, -75.8), (16.3, -75.8), (13.5, -72.9), (13.5, -68.1)]
    p.append(part(s.ring(base), 0, 7.0))
    block(-20, 14, -68.1, -60, 12.0)
    p.append(part(s.circle(-2.7, -86.5, 17.5, 8), 7.0, 18.0, 11.0, 'pyramidal'))
    # Its mark: the Fifth Avenue front, three arches between the paired columns, the wings and the steps.
    mark = ['..##.#.##..',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '...#####...',
            '..#######..']
    # Seen from Fifth Avenue: the camera looks west-north-west at the Great Hall's front.
    return {'o': h.mapped['o'], 'p': p, 'v': 299, 'g': mark}
