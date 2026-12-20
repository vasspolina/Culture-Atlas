"""Pallant House Gallery, 9 North Pallant, Chichester: the Queen Anne house of 1712 (built for Henry Peckham) and the
wing by Colin St John Wilson with Long & Kentish (MJ Long), opened in June 2006.

The house and the wing stand at the north-east corner of the crossroads of the four Pallants. The house fronts North
Pallant behind its railings and the gate piers with the stone birds. It has five bays and two tall storeys over a
half-basement, with a parapet and a hipped tiled roof behind it. North of it, on the street line, the wing shows a
glazed terracotta bay and a brick block with the entrance cut into it. Behind them the wing runs east, about 45 m
along its gallery spine (published), and drops to a lower white-rendered range on the courtyard garden's east side.
Sources: the photographs on Wikimedia Commons ("Pallant House a.jpg", "Pallant House Gallery a/b/e/g/h.jpg", geograph
4329863, all from North Pallant or the courtyard), Wikipedia, and reviews of the wing. OpenStreetMap maps the whole
group as one footprint (way 157055522, four levels, flat roof). That outline fits the photographs and is kept as the
ground. The parts are placed on its corners. The garden is the notch between the house and the east range.
Every height is estimated from the photographs: the house parapet at 11.5 m and its ridge at 15 m, the brick block
13.5 m, the terracotta bay 14.5 m, the gallery range 12.5 m with a rooflight strip, the courtyard range 9 m. The
use of the low eastern range along East Pallant is not confirmed by any source.
`along` runs up North Pallant, north, from the corner with East Pallant; `out` runs east, away from the street.
The house front is at out = -25.2, the wing's street front at -27.5.
"""


def draw(h):
    s = h.site(13.6)
    part = h.part
    p = []
    # The house: five bays, 21 m along the street and 12 m deep, to its parapet; a hipped roof behind; two stacks.
    p.append(part(s.ring([(-22.5, -25.2), (-1.6, -25.2), (-4.1, -14.2), (-21.6, -13.4)]), 0, 11.5))
    p.append(part(s.box(-21.8, -2.6, -24.5, -14.3), 11.0, 15.0, 4.0, 'hipped'))
    p.append(part(s.box(-21.0, -19.6, -18.5, -15.5), 11.0, 16.6))
    p.append(part(s.box(-4.9, -3.5, -18.5, -15.5), 11.0, 16.6))
    # The wing on the street: the glazed terracotta bay beside the house, then the brick block with the entrance.
    p.append(part(s.box(-1.6, 2.5, -26.9, -14.0), 0, 14.5))
    p.append(part(s.box(2.5, 11.0, -27.5, -14.0), 0, 13.5))
    # The gallery range running east along its spine, top-lit by a strip of rooflights.
    p.append(part(s.ring([(-3.0, -20.0), (11.2, -20.1), (13.6, 9.8), (6.7, 10.3), (-2.8, 1.3)]), 0, 12.5))
    p.append(part(s.box(3.0, 7.5, -12.0, 7.0), 12.5, 13.6))
    # The lower range on the garden's east side, out to East Pallant.
    p.append(part(s.ring([(-2.8, 1.3), (6.7, 10.3), (7.3, 19.2), (5.8, 19.3), (6.7, 25.0), (0.7, 28.0), (-14.8, 1.9)]), 0, 9.0))
    # The ground: OpenStreetMap's outline of the house and the wing together.
    o = [[-0.7778395, 50.835333], [-0.7777408, 50.8353219], [-0.7777359, 50.8353214], [-0.777315, 50.835278],
         [-0.7773297, 50.8352172], [-0.777205, 50.8352036], [-0.777209, 50.8351901], [-0.7771272, 50.835185],
         [-0.7771057, 50.8351274], [-0.7775175, 50.8350469], [-0.7774866, 50.8351528], [-0.7777052, 50.8351748],
         [-0.7777521, 50.8350198], [-0.7779182, 50.8350376], [-0.7778489, 50.8352194], [-0.7778729, 50.835221],
         [-0.7778395, 50.835333]]
    # Its mark: from North Pallant, the wing's tall block at left, the house's two rows of windows and its door.
    mark = ['...........',
            '###........',
            '###.#######',
            '###.#.#.#.#',
            '###.#######',
            '###.#.#.#.#',
            '###.#######',
            '###.##.####',
            '###########']
    # Seen from North Pallant: the camera looks east-south-east at the house front and the wing beside it.
    return {'o': [o], 'p': p, 'v': 104, 'g': mark}
