"""Galleria Borghese: the Casino Nobile of Villa Borghese Pinciana, Rome (Flaminio Ponzio from 1607, finished by
Giovanni Vasanzio by 1633; interiors remade by Antonio and Mario Asprucci in the 1770s; the double stair rebuilt later).

No published dimensions were found; the figures are estimates from OpenStreetMap's outline (way 50842218, "Casino
Nobile di Villa Borghese"), Esri World Imagery (an oblique view, roofs leaning north-west) and Wikimedia Commons
photographs: the main front from the piazzale ("Villa Borghese Pinciana in Rom.jpg", "IT-Rom-villa-borghese.jpg",
"Villa Borghese Pinciana (building).jpg"), the garden front ("Roma Galleria Borghese retro.jpg"), the north-west side
("Roma Galleria Borghese fianco.jpg"), and Alessandro Specchi's engraving of the front (1699).

The mapped outline is a clean set of rectangles and is kept: the main block 45.2 m wide and 22.2 m deep, with the
garden range behind it 56.8 m long and 13.4 m deep, standing 6 m out past each end. The front facing the piazzale
(south-west) has two wings, each about 12.6 m wide, flanking a slightly recessed centre with the five-arched loggia,
the double stair and a balustraded terrace; the centre rises a little above the wings. Two square towers rise from the
ends of the garden range, placed from the leaning tower roofs in the aerial view. Estimated heights, scaled from the
45.2 m width in the frontal photograph: wing eaves 23.5 m, centre 25 m, low hipped roofs, the towers to about 35 m.
The roof lanterns over each wing are the chimneys seen in every front view.

`along` runs along the main front from its north-west corner (0) to its south-east corner (45.2); `out` runs square to
it towards the piazzale: the front of the wings is at out = 0, the garden front at out = -35.6.
"""


def draw(h):
    s = h.site(129, 41.9142053, 12.4918576)
    part = h.part
    p = []
    # The front wings, each two bays wide, with low hipped roofs.
    p.append(part(s.box(0, 12.6, -22.2, 0), 0, 26.0, 2.5, 'hipped'))
    p.append(part(s.box(32.6, 45.2, -22.2, 0), 0, 26.0, 2.5, 'hipped'))
    # The centre between them, set back over the loggia and a little taller, roofed over the great hall.
    p.append(part(s.box(12.6, 32.6, -22.2, -3.5), 0, 28.0, 3.0, 'hipped'))
    # The loggia's terrace and the double stair down to the piazzale.
    p.append(part(s.box(16.0, 29.2, -3.5, 1.5), 0, 3.3))
    p.append(part(s.box(13.2, 16.0, -3.5, 1.5), 0, 1.7))
    p.append(part(s.box(29.2, 32.0, -3.5, 1.5), 0, 1.7))
    # The garden range behind, standing out past both ends of the main block.
    p.append(part(s.box(-6.0, 50.8, -35.6, -22.2), 0, 26.0, 2.5, 'hipped'))
    # The two towers at the ends of the garden range.
    for a in (-4.0, 39.2):
        p.append(part(s.box(a, a + 10.0, -34.6, -23.4), 0, 35.0, 2.0, 'hipped'))
    # The chimney lanterns over the front wings.
    for a in (5.6, 38.2):
        p.append(part(s.box(a, a + 1.4, -6.8, -5.4), 23.5, 28.5, 0.8, 'pyramidal'))
    # The ground it covers, as OpenStreetMap outlines it.
    o = s.ring([(45.2, 0), (0, 0), (0, -22.1), (-6.0, -22.1), (-6.0, -35.6), (50.8, -35.6), (50.8, -22.3), (45.2, -22.3)])
    # Its mark: the front from the piazzale, the two towers behind, the loggia's arches below the terrace.
    mark = ['..##...##..',
            '..##...##..',
            '..##...##..',
            '###########',
            '###########',
            '###.....###',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the piazzale: the camera looks north-east at the front.
    return {'o': [o], 'p': p, 'v': 39, 'g': mark}
