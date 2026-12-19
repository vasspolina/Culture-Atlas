"""Fotografiska in Stora Tullhuset (Kungl. Tullhuset), Stadsgårdskajen, Södermalm (attributed to Ferdinand Boberg,
built 1906-1910; converted for Fotografiska, opened 2010).

From photographs on Wikimedia Commons: the quay front seen across the water from Skeppsholmen ("Stora Tullhuset
Stockholm seen from Skeppsholmen 2022-09-20 01.jpg", "Fotografiska, seen from Strömmen.jpg", "Stora Tullhuset,
Stadsgårdskajen, 2015-10-04.JPG"), the west end and street side from Katarinavägen ("Stora Tullhuset housing
Fotografiska, seen from Katarinavägen, Stockholm, 2012.jpg") and the west entrance front ("Stora tullhuset 2012a.jpg").
Swedish Wikipedia gives the layout: a high part to the east and a long low part to the west. The footprint is
OpenStreetMap's (way 40153273, named Stora Tullhuset): a clean rectangle 129.2 m by 18.1 m. Every height is
estimated by scaling the near-square view from Skeppsholmen against that 129 m length: the high block about 37 m
long, eaves at about 19.5 m under a hipped roof to about 23.5 m; the long low part with walls to about 12.3 m, a
gabled roof and a glazed monitor along its ridge to about 16.5 m, its ground floor set back on the street side behind
an arcade; the two-storey west block, about 22 m long, under a hipped roof, with the brick chimney on its axis set
just behind the entrance front, its base to about 16 m and the stack to about 24 m.

`along` runs east along the quay from the building's northwest corner (bearing 100.5); `out` runs south from the
water front towards Stadsgårdsleden. The west block is along 0 to 22, the low part 22 to 92, the high block 92 to 129.2.
"""


def draw(h):
    s = h.site(100.5, 59.3180752, 18.0846552)
    part = h.part
    D = 18.1
    p = []
    # The west block: two storeys of brick under a hipped roof, the entrance front facing west.
    p.append(part(s.box(0, 22, 0, D), 0, 16.5, 4.5, 'hipped'))
    # The chimney on the west front's axis: a brick base rising through the roof, then the square stack.
    p.append(part(s.box(2.5, 7.0, 6.8, 11.3), 0, 16.0))
    p.append(part(s.box(3.6, 5.9, 7.9, 10.2), 16.0, 24.0))
    # The long low part: the ground floor set back behind the street arcade, the upper storey over it on columns.
    p.append(part(s.box(22, 92, 0, D - 3.0), 0, 4.5))
    for a in range(22, 92, 7):
        p.append(part(s.box(a + 6.4, a + 7.0, D - 0.6, D), 0, 4.5))
    p.append(part(s.box(22, 92, 0, D), 4.5, 15.0, 2.7, 'gabled'))
    # The glazed monitor along the ridge.
    p.append(part(s.box(24, 90, 6.5, 11.6), 14.0, 16.5, 1.0, 'gabled'))
    # The high block at the east end: four storeys and a hipped roof with a small lantern.
    p.append(part(s.box(92, 129.2, 0, D), 0, 23.5, 4.0, 'hipped'))
    p.append(part(s.box(107, 114, 7.5, 10.6), 22.5, 24.6, 0.8, 'hipped'))
    o = s.box(0, 129.2, 0, D)
    # Its mark: the quay front as seen across the water, the high block at the left, the chimney over the west block.
    mark = ['........#..',
            '.###....#..',
            '#####...#..',
            '#####.#####',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the water, as from Skeppsholmen: the camera looks south-southwest at the quay front.
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
