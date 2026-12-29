"""BenCab Museum, Asin Road, Tuba, Benguet (Raymund Sarmiento; built 2008 to 2009 by the Lakad Pilipinas blog's account).

Plan: OpenStreetMap's outline, trimmed and split with Esri's aerial, which shows two roofs in front where the map also
takes in the paved court. Shapes: a photograph of the whole south-west side from across the valley (philvisualarts
blog), and photographs of the street entrance on Flickr, the artepinas blog and Wikimedia Commons. The museum stands on
a steep slope: from the road only the upper part shows, a dark slate wall with the museum's name and a white slotted
canopy beside it; toward the garden the long gallery block shows two tall gallery floors with balconies over the cafe
level. The ground is drawn flat, at the cafe level, so the street front is drawn some 8 m taller than it looks from the
road. No height is published: about 14.5 m in all, scaled from the mapped length in the valley photograph.
The roof's gentle rise toward the road is a guess at the half barrel roof the blog describes. The brown-roofed building
to the east and its white extension are left out: no source says that they are the museum's.
`along` runs south-east with the gallery block (bearing 130.1), `out` runs down toward the garden, both from the pin.
"""


def draw(h):
    s = h.site(130.1, 16.4105716, 120.5502959)
    part = h.part
    p = []
    # The gallery block: the cafe level set back, two gallery floors above it.
    p.append(part(s.box(-5.8, 23.9, -4.9, 9.0), 0, 4.4))
    p.append(part(s.box(-5.8, 23.9, -4.9, 10.1), 4.4, 14.0))
    p.append(part(s.box(-6.4, 25.2, -5.4, 11.8), 14.0, 14.4))        # the oversailing roof, lowest on the garden side
    p.append(part(s.box(-6.4, 25.2, -5.4, 6.0), 14.4, 14.8))
    p.append(part(s.box(-6.4, 25.2, -5.4, 0.5), 14.8, 15.1))
    # The balconies: a parapet round each. The lower one is longer and runs on over the block at the south-east end.
    p.append(part(s.box(23.9, 28.0, 3.5, 12.9), 0, 4.4))
    p.append(part(s.box(2.5, 28.4, 10.1, 13.2), 4.4, 4.9))
    p.append(part(s.box(2.5, 28.4, 13.0, 13.3), 4.9, 5.9))
    p.append(part(s.box(28.1, 28.4, 3.5, 13.3), 4.4, 5.9))
    p.append(part(s.box(23.9, 28.4, 3.5, 10.1), 4.4, 4.9))
    p.append(part(s.box(3.5, 25.6, 10.1, 12.4), 9.2, 9.7))
    p.append(part(s.box(3.5, 25.6, 12.2, 12.5), 9.7, 10.7))
    p.append(part(s.box(23.9, 25.6, 4.0, 10.1), 9.2, 9.7))
    p.append(part(s.box(25.4, 25.7, 4.0, 12.5), 9.7, 10.7))
    # The slate-clad stair tower where the front part joins the gallery block.
    p.append(part(s.box(-7.6, -5.8, 2.0, 9.6), 0, 14.2))
    p.append(part(s.box(-7.6, 0, -9.4, -4.9), 0, 13.6))
    # The front part: two flat-roofed blocks and a small one at the north-west end with a balcony to the garden.
    p.append(part(s.box(-15.6, -2.5, -17.0, -7.5), 0, 13.6))
    p.append(part(s.box(-16.0, -2.1, -17.4, -7.0), 13.6, 13.9))
    p.append(part(s.box(-19.3, -11.7, -22.2, -14.2), 0, 13.6))
    p.append(part(s.box(-19.6, -11.4, -22.4, -13.9), 13.6, 13.9))
    p.append(part(s.box(-20.6, -15.6, -14.2, -8.0), 0, 13.3))
    p.append(part(s.box(-20.6, -16.0, -8.0, -6.6), 9.2, 10.3))
    # The slate wall that carries the name, and the canopy over the way in.
    p.append(part(s.box(-19.3, -8.6, -22.9, -22.2), 0, 14.6))
    p.append(part(s.box(-9.4, -4.0, -22.4, -15.5), 11.0, 11.5))
    p.append(part(s.box(-9.6, -2.5, -21.0, -17.0), 0, 8.0))          # the court's edge and steps in front of the door
    outline = [(-19.3, -22.9), (-8.6, -22.9), (-8.6, -21.0), (-2.5, -21.0), (-2.5, -9.4), (0, -9.4), (0, -4.9), (23.9, -4.9),
               (23.9, 3.5), (28.4, 3.5), (28.4, 13.3), (2.5, 13.3), (2.5, 10.1), (-7.6, 10.1), (-7.6, -6.6), (-20.6, -6.6),
               (-20.6, -14.2), (-19.3, -14.2)]
    mark = ['....#######',
            '####.......',
            '#..########',
            '####.#.#.#.',
            '#..########',
            '####.#.#.##',
            '.##########',
            '...#.#.#.##',
            '...########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 60, 'g': mark}
