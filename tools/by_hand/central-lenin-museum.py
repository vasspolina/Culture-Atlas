"""Central Lenin Museum (1936 to 1993), Moscow: the former Moscow City Duma building, Ploshchad Revolyutsii 2/3
(Dmitry Chichagov, competition won 1886/1890, built 1890 to 1892, Russian Revival in red brick). Today the State
Historical Museum's Museum of the Patriotic War of 1812.

A long block of three tall storeys between Voskresenskaya (now Manezhnaya) Square on the north-west and the courtyards
of the old Mint on the south-east, with the Resurrection Gate at its south-west end and Revolution Square at its
north-east end. On the long front to the square stand two pavilions under steep truncated hipped roofs with
cresting (drawn as mansard, the shape that keeps the flat top): one projecting resalit in the south-western half and one over the north-eastern end, with a lower stretch between
them and a one-storey tented porch with an arcade in front of the north-eastern pavilion.

Sources: OpenStreetMap relation 4137487 ("Здание городской думы", architect D. N. Chichagov, start_date 1892, height
20, 3 levels), whose outline is kept as it is: a rectangle of 108 by 48.4 m with the resalit (43 m wide, 4.7 m deep)
on the north-west front and a small annex on the north-east end. ru.wikipedia ("Здание городской думы (Москва)")
for the architect, dates and the tented porch. Massing from Wikimedia Commons photographs of the north-west front:
"2014 Moscow Lenin Museum.JPG", "Здание Городской думы на площади Революции 2023 01.jpg", "Moscow, old City Duma
building, 2016.jpg" and "Moscow - Museum of the War of 1812 and the State Historical Museum from Manezhnaya
Square.jpg". Published: the outline and OpenStreetMap's 20 m. Estimated from the photographs: walls of the lower
stretches 18 m with a low roof to 21 m, pavilion walls 21.5 m with roofs 9 m high (top 30.5 m), the porch 7.5 m
with a 3 m hip; the depth of the pavilion roofs and of the south-eastern half (left flat, its courts unseen) are
guesses.

`along` runs north-east (bearing 48) along the front to Manezhnaya Square, from the building's west corner by the
Resurrection Gate (along 0) to Revolution Square (along 108); `out` runs south-east, into the block, from that
front (out 0) to the back (out 48.4). The record's pin stands about 110 m north-east of the building, on Revolution
Square near the metro.
"""


def draw(h):
    s = h.site(48, 55.7560639, 37.6178027)
    P = h.part
    o = s.ring([(0, 0), (32.3, 0), (32.3, -4.7), (74.7, -4.7), (74.7, 0), (107.9, 0), (107.9, 9.8), (114.3, 9.8),
                (114.3, 16.1), (107.9, 16.1), (107.9, 39.0), (102.9, 39.0), (102.9, 48.4), (0, 48.4)])
    p = [
        # the body: lower stretches with a low roof
        P(s.box(0, 107.9, 0, 39.0), 0, 21, 3, 'hipped'),
        P(s.box(0, 102.9, 39.0, 48.4), 0, 18),
        # the south-western resalit and its tall roof
        P(s.box(32.3, 74.7, -4.7, 30), 0, 21.5),
        P(s.box(33.3, 73.7, -3.7, 29), 21.5, 30.5, 9, 'mansard'),
        # the north-eastern pavilion over the end of the block
        P(s.box(78, 102, 0, 36), 0, 21.5),
        P(s.box(79, 101, 1, 35), 21.5, 30.5, 9, 'mansard'),
        # the low corner at the north end, with its small hip
        P(s.box(102, 107.9, 0, 12), 18, 22, 4, 'hipped'),
        # the tented porch in front of the north-eastern pavilion, and the annex on Revolution Square
        P(s.box(80, 92, -7, 0), 0, 10.5, 3, 'hipped'),
        P(s.box(107.9, 114.3, 9.8, 16.1), 0, 8),
    ]
    g = ['...........',
         '.##....###.',
         '####..#####',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [o], 'p': p, 'v': 138, 'g': g}
