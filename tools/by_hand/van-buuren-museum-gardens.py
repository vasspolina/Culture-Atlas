"""Villa van Buuren, Avenue Leo Errera 41, Uccle, Brussels (Leon Govaerts and Alexis Van Vaerenbergh, 1924 to 1928,
after first sketches by Johan Franco; Amsterdam School brick outside, Art Deco inside), now the Van Buuren Museum.

There is no mapped file. The footprint is OpenStreetMap's (way 224919303, named Villa van Buuren, from UrbIS), about
19 by 19 m at the north-east corner of the gardens; the record's pin stands in the gardens about 70 m to the
south-west. From the photographs on Wikimedia Commons (category Exterior of Villa van Buuren: "Museum van Buuren
Brussels Belgium.jpg", the garden front from the lawn; "Museum Van Buuren 20.jpg", "23.jpg", the garden and south
corner; "Musee ... Avenue Leo Errera 41.jpg", the villa behind its stone neighbour from the street) and a satellite
tile: red brick, two storeys under very steep tiled roofs, the garden front (west) with two tall gables, the lower
one with the deep latticed window, the taller one over the glazed bay, a lower wing with the conservatory at the
north-west corner, a gable turned south over the terrace. Only the dates and architects are published; every height
is estimated from the photographs: eaves about 7.5 m, the tall gable's apex about 16.5 m, the lower one about 14 m,
the north-west wing about 10 m, the chimney about 17.5 m. Dormers, canopies and the terrace walls are left out.
`along` runs east (bearing 85), from the garden front towards Avenue Leo Errera; `out` runs south, towards the lawn.
"""


def draw(h):
    s = h.site(85, 50.81005, 4.35378)
    part = h.part
    p = []
    # The main block, two storeys under a hipped roof (the north half, behind the gables).
    p.append(part(s.box(-4.3, 8.2, -8.8, 6.2), 0, 12.5, 5.0, 'hipped'))
    # The tall gable on the garden front, over the glazed bay; its ridge runs east into the house.
    p.append(part(s.box(-4.3, 5.5, 0.6, 6.2), 0, 16.5, 9.0, 'gabled'))
    # The lower gable with the latticed window, standing forward of it.
    p.append(part(s.box(-6.2, 3.5, -5.2, 0.6), 0, 14.0, 6.5, 'gabled'))
    # The gable turned south at the east end, over the terrace.
    p.append(part(s.box(4.0, 8.2, -3.0, 6.2), 0, 15.0, 7.5, 'gabled'))
    # The ground-floor bay on the south front.
    p.append(part(s.box(-1.3, 5.0, 6.2, 7.7), 0, 3.8))
    # The north-west wing with the conservatory.
    p.append(part(s.ring([(-1.1, -8.8), (-3.3, -11.9), (-7.4, -8.8), (-8.9, -7.5), (-6.9, -4.6), (-6.1, -5.2),
                          (-4.3, -5.2), (-4.3, -8.8)]), 0, 10.0, 3.0, 'hipped'))
    # The entrance projection towards the street.
    p.append(part(s.box(8.2, 9.7, -4.8, 0.3), 0, 7.0, 2.0, 'hipped'))
    # The brick chimney beside the tall gable.
    p.append(part(s.box(5.6, 6.6, 1.0, 2.0), 12.0, 17.5))
    outline = [(-3.3, -11.9), (-7.4, -8.8), (-8.9, -7.5), (-6.9, -4.6), (-6.1, -5.2), (-6.2, 0.9), (-4.2, 0.9),
               (-4.3, 6.2), (-1.3, 6.3), (-1.1, 7.7), (5.0, 7.6), (5.1, 6.0), (8.2, 6.0), (8.1, 0.3), (9.7, 0.3),
               (9.7, -4.8), (6.9, -4.8), (6.8, -8.7), (-1.1, -8.8)]
    o = s.ring(outline)
    # Its mark: the garden front, two steep gables side by side, the taller on the right.
    mark = ['.......#...',
            '......###..',
            '..#..#####.',
            '.###.#####.',
            '#####.###..',
            '###########',
            '###########',
            '#.##.##.##.',
            '###########']
    # The garden front faces west, so the camera looks east.
    return {'o': [o], 'p': p, 'v': 85, 'g': mark}
