"""Montserrat Cultural Centre, Little Bay (completed 2006-07; an auditorium of about 500 seats, since 2025 run by the Montserrat
Arts Council, which had it renovated in 2025-26).

A long two-storey hall under one red hipped roof, its north-west end six bays wide; on the long side towards the bay a
two-storey arched entrance porch near that end, then a verandah on columns, and at the far end a lower cross block
with its own hipped roof that stands out on both sides. From photographs captioned as the centre (alluringworld.com and
visitmontserrat.com, before the renovation; zjbradio.com, after it), OpenStreetMap's outline (way 381894085, named for
the centre) and Esri World Imagery, which is coarse here but shows the red roof where the outline lies. Heights are
read from the photographs against the mapped end of 23.5 m and the two storeys: eaves about 7.5 m, ridge about 12 m,
the porch about 8.8 m, the end block about 6 m to the eaves and 9 m to the ridge. The verandah is not drawn apart from
the hall: the mapped outline does not separate it.
The frame runs with the hall to the south-east (`along`) and out towards the bay, to the south-west (`out`), its
middle the record's pin.
"""


def draw(h):
    s = h.site(156, 16.7975946, -62.202305)
    hall = [(-30.8, -10.7), (12.4, -10.7), (12.4, 10.7), (-10.6, 10.7), (-11.0, 12.5), (-30.8, 12.6)]
    roof = [(-30.8, -10.7), (12.4, -10.7), (12.4, 11.6), (-30.8, 11.6)]
    p = [h.part(s.ring(hall), 0, 7.5),
         h.part(s.ring(roof), 7.5, 12.0, 4.5, 'hipped'),
         # the entrance porch
         h.part(s.box(-23.8, -17.4, 12.5, 15.2), 0, 8.8),
         # the cross block at the south-east end
         h.part(s.box(12.4, 21.0, -15.2, 15.5), 0, 6.0),
         h.part(s.box(12.4, 21.0, -15.2, 15.5), 6.0, 9.0, 3.0, 'hipped')]
    mark = ['...........',
            '..####.....',
            '.########..',
            '###########',
            '###########',
            '#.###.#.#.#',
            '###.#######',
            '#.#.#.#.#.#',
            '###.#######']
    o = [s.ring([(21.0, 15.5), (12.4, 15.5), (12.4, 10.7), (-10.6, 10.7), (-11.0, 12.5), (-17.4, 12.5), (-17.4, 15.2), (-23.8, 15.2),
                 (-23.8, 12.6), (-30.8, 12.6), (-30.8, -10.7), (12.4, -10.7), (12.4, -15.2), (21.0, -15.2)])]
    return {'o': o, 'p': p, 'v': 80, 'g': mark}
