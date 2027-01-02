"""Museo Castromediano, Lecce: a former Jesuit college (the Collegio Argento, founded in 1888), three flat-roofed wings
of two very tall storeys round a yard, with a small forecourt cut into the front; the yard was filled for the museum by
Franco Minissi with a low hall, a round building roofed by a disc, a round tower and a sunken theatre.

Plan: the region's 1:5,000 map (Regione Puglia), walls at ground level; it agrees with the region's aerials of 2011 and
2023, which lean opposite ways. Heights: the two aerials give them in proportion (a roof moves between them by its
height), the front photographs give the scale: the forecourt is 18 m wide on the map, which puts the top of the front at
14.5 m, and a man standing at the door gives 13.5 to 14 m. From that: round tower 10 m, disc 7 m, low hall about 5 m
(each give or take 1 m). Photographs seen: the forecourt from four standpoints (byzantineitaly.it, artribune.com,
leccenews24.it, journeys.klebanoff.com), both front corners (artsupp.com). No photograph shows the round buildings from
outside: their form comes from the aerials alone. Estimated: the link between tower and front, the depth of the theatre.
`along` runs south-east along the front; `out` runs south-west, towards Viale Gallipoli.
"""


def draw(h):
    s = h.site(127, 40.347126, 18.17051)
    part = h.part
    H = 14.5
    hall = [(-22.3, -45.6), (-23.3, -52.8), (-22.4, -53.7), (-15.5, -54.7), (-11.8, -50.8), (-9.0, -52.6), (-5.9, -53.7),
            (-1.6, -54.3), (-.8, -56.9), (16.4, -59.6), (20.4, -56.3), (21.4, -44.4), (20.5, 11.5), (-9.5, 11.5),
            (-8.9, 7.5), (-8.8, 5.7), (-4.2, 3.0), (-4.8, 1.2), (-4.9, -.7), (-4.4, -3.3), (-8.1, -3.7), (-11.4, -5.0),
            (-13.9, -6.6), (-15.6, -8.1), (-17.0, -9.9), (-18.2, -11.8), (-19.0, -14.0), (-19.6, -16.6), (-22.3, -16.6)]
    theatre = [(5.3, -30.1), (3.0, -31.7), (.9, -32.7), (-3.5, -33.7), (-8.0, -33.3), (-10.0, -32.7), (-11.2, -36.7),
               (-10.7, -40.5), (-8.8, -43.8), (-5.8, -46.2), (-2.1, -47.2), (1.7, -46.7), (5.1, -44.8), (7.4, -41.7),
               (8.5, -38.0), (8.0, -34.2), (7.2, -32.5)]
    p = [  # the college: two long wings and the front between them
         part(s.ring([(-31.5, -45.7), (-22.3, -45.7), (-22.3, 11.5), (-10.3, 11.5), (-10.3, 33.6), (-31.8, 33.4)]), 0, H),
         part(s.box(-10.3, 8.0, 11.5, 21.9), 0, H),
         part(s.ring([(15.3, -44.4), (23.5, -44.5), (27.9, 12.7), (29.5, 34.5), (8.1, 33.9), (8.0, 11.5), (19.5, 11.5),
                      (19.5, -19), (15.3, -19)]), 0, H),
         # Minissi's rooms in the yard
         [[s.ring(hall), s.ring(theatre)], 0, 4.9, 0, '', None, 0],
         part(s.circle(-3.4, -18, 15.5, 48), 0, 6.2),
         part(s.circle(-3.4, -18, 13.6, 48), 6.2, 7.2),
         part(s.circle(-3.4, -18, 2.8, 24), 7.2, 8.2, 1, 'dome'),
         part(s.circle(3.9, -.2, 9, 48), 0, 10)]
    outline = s.ring([(-31.5, -45.7), (-23.4, -45.6)] + hall[1:12] + [(23.5, -44.5), (27.9, 12.7), (29.5, 34.5), (8.1, 33.9),
                      (8.0, 21.9), (-10.3, 21.9), (-10.3, 33.6), (-31.8, 33.4)])
    mark = ['####...####',
            '####...####',
            '#.#######.#',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '#####.#####']
    # Seen over the forecourt, from the south corner.
    return {'o': [outline], 'p': p, 'v': 15, 'g': mark}
