"""MAN, Museo d'Arte della Provincia di Nuoro, Via Sebastiano Satta 27, Nuoro: the four-storey white building on the corner of Via Manara, put up in
the 1920s and a museum since 1999 (cultura.gov.it).

Plan: OpenStreetMap's outline, which agrees with the Region of Sardinia's 1:2,000 town map to 0.6 m. Heights: worked out from a photograph of the
corner (www.museoman.it / pinimg), whose camera was solved from the 15.1 m of front between the corner and the bend: floor lines about 5.8, 9.1
and 12.3 m, roof edge 15.5 m, above the street at the corner. Good to about 1 m. Seen: the street fronts; the flat roof from above. Estimated: the low
annex in the yard (4 m). The street climbs about 2 m along the front; the model stands on level ground. The museum's second house on Piazza Satta,
bought later, is a separate building and is left out, as are the balconies.

`along` runs east, `out` south, both from the pin.
"""


def draw(h):
    s = h.site(90, 40.3215337, 9.3337085)
    part, r = h.part, s.ring
    main = [(-13.6, 7.5), (0.2, 1.3), (13.7, -2.5), (15.0, 2.7), (3.2, 6.4), (0.6, 7.2), (1.4, 12.9), (-1.7, 13.6), (-1.6, 17.5), (-11.6, 20.0)]
    slab = [(-14.0, 7.3), (0.0, 0.9), (13.7, -2.9), (15.0, 2.7), (3.2, 6.4), (0.6, 7.2), (1.4, 12.9), (-1.7, 13.6), (-1.6, 17.5), (-11.9, 20.1)]
    p = [part(r(main), 0, 15.2), part(r(slab), 15.2, 15.5),
         part(r([(0.6, 7.2), (3.2, 6.4), (4.3, 12.3), (1.4, 12.9)]), 0, 4.0)]
    mark = ['.#########.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the street corner to the west-north-west: the front on Via Satta on the left, the side on Via Manara on the right.
    return {'o': [r([(-13.6, 7.5), (0.2, 1.3), (13.7, -2.5), (15.0, 2.7), (3.2, 6.4), (4.3, 12.3), (-1.7, 13.6), (-1.6, 17.5), (-11.6, 20.0)])],
            'p': p, 'v': 120, 'g': mark}
