"""Museo Archeologico Nazionale di Pontecagnano: a tall square hall between two lower glazed wings, with concrete stair blocks.

The museum's displays opened in this purpose-built modern building in 2007 (cultura.gov.it and opencampania.it). The plan
starts from OpenStreetMap's single outline (way 901917723); its corners fit the hall, the wings and the blocks once the
lean of the Esri satellite picture of 9 October 2025 is taken off. Seen on photographs (cultura.gov.it, cilentano.it and
others): a wing's long glass front of two storeys behind a balcony, between two concrete end walls; the hall's glass wall
with a gallery under a deep white metal roof; a concrete block with a brick front.
Estimated: all heights. The hall's shadow gives about 11.8 m; the wings and blocks, which shift about 0.7 times as much
as the hall between two satellite pictures, about 8.5 m and 8 m. The balcony levels, the depth of the overhangs, the height
of the links between hall and wings, and the second wing's outer front (drawn like the first) are guesses.
`along` runs north-north-east, `out` east-south-east towards the car park; both start at the record's pin.
"""


def draw(h):
    s = h.site(33.5, 40.64009, 14.87914)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, min(o0, o1), max(o0, o1)), base, top))

    # The hall: glass under a deep roof box, with a gallery round it.
    a0, a1, o0, o1 = -18.5, 28.2, -19.5, 19.7
    box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5, 0, 9.4)
    box(a0 + .3, a1 - .3, o0 + .3, o1 - .3, 4.2, 4.6)
    box(a0, a1, o0, o1, 9.4, 11.8)
    # The two wings: glass fronts behind a balcony, between concrete end walls, under a flat roof.
    for w0, w1, k, inner, outer in ((-16.8, 23.5, 1, 26.4, 39.8), (-17.0, 26.0, -1, 26.5, 40.0)):
        box(w0 + .5, w1 - .5, k * inner, k * (outer - 1.8), 0, 8.0)
        box(w0, w0 + .5, k * inner, k * outer, 0, 8.5)
        box(w1 - .5, w1, k * inner, k * outer, 0, 8.5)
        box(w0 + .5, w1 - .5, k * (outer - 1.8), k * (outer - .3), 4.0, 4.3)
        box(w0 + .5, w1 - .5, k * inner, k * (outer - .3), 8.0, 8.4)
        # The two links to the hall.
        box(-5.6, -2.4, k * (19.5 - 1.5), k * inner, 0, 7.5)
        box(9.8, 13.0, k * (19.5 - 1.5), k * inner, 0, 7.5)
    # The four concrete blocks, two on each of the other sides.
    for b0, b1, c0, c1 in ((-26.6, a0 + 1.5, -15.5, -8.0), (-26.6, a0 + 1.5, 6.2, 13.6),
                           (a1 - 1.5, 37.7, -15.7, -8.5), (a1 - 1.5, 37.7, 9.5, 17.0)):
        box(b0, b1, c0, c1, 0, 8.0)
    o = [(-17.0, -40.0), (26.0, -40.0), (26.0, -26.5), (13.0, -26.5), (13.0, o0), (a1, o0), (a1, -15.7), (37.7, -15.7),
         (37.7, 17.0), (a1, 17.0), (a1, o1), (13.0, o1), (13.0, 26.4), (23.5, 26.4), (23.5, 39.8), (-16.8, 39.8),
         (-16.8, 26.4), (-5.6, 26.4), (-5.6, o1), (a0, o1), (a0, 13.6), (-26.6, 13.6), (-26.6, -15.5), (a0, -15.5),
         (a0, o0), (-5.6, o0), (-5.6, -26.5), (-17.0, -26.5)]
    # Its mark: the tall hall behind a wing's long glass front.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the south corner: a glass wing to the right, two concrete blocks to the left.
    return {'o': [s.ring(o)], 'p': p, 'v': 335, 'g': mark}
