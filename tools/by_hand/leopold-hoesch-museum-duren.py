"""Leopold-Hoesch-Museum, Düren, Hoeschplatz 1: a neo-baroque ashlar building by Georg Frentzen, opened in 1905, rebuilt by
1952 without its domes after the air raid of 1944, and Peter Kulka's plain brick extension behind it (the Günther Peill Forum,
opened in 2010) (leopoldhoeschmuseum.de/de/museum/geschichte-architektur). The paper museum next to it is another building.

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model (DENW40AL1000LWDt
and DENW40AL1500003L). Heights are above the square: old walls 13.3 m, curved pediment 19.2 m, middle roof 18.4 m, side roofs
16.2 m, extension 13.2 m, glass joints between old and new 11.8 m. Photographs seen: baukunst-nrw.de, leopoldhoeschmuseum.de, peterkulka.de,
kulturraum.nrw, chinese-architects.com (front, both sides, back corner). Estimated: the underside of the metal-clad box that
overhangs at the back (5.9 m, from the side photograph), the stair's number of steps, and the shape of the pediment's shoulders.
Left out: statues, vases, relief, small skylights, roof plant.

Frame: h.site(62.8, 50.80143, 6.47933): `along` runs east-north-east with the front, `out` runs south-south-east away from
Hoeschplatz, so the front stands at out = -14; in metres from a point 8 m south of the record's pin (which stands on the building).
"""


def draw(h):
    A = 62.8
    s = h.site(A, 50.80143, 6.47933)
    b, r = s.box, s.ring

    def across(ring, base, top, roof, shape):       # a roof whose ridge runs along `out`
        q = h.part(ring, base, top, roof, shape)
        q[5] = A
        return q
    middle = [(-8.8, 1.4), (-8.8, -11.4), (-7.7, -11.6), (-7, -12.5), (-6.7, -13.3), (-6.7, -14.3), (5.3, -14.4), (5.3, -13.5), (5.8, -12.4),
              (6.8, -11.7), (7.8, -11.6), (7.8, 1.3)]
    P = [h.part(r([(-21.5, -11.2), (-8.8, -11.4), (-8.8, 1.4), (-21.3, 1.6)]), 0, 13.3),        # old wings
         h.part(r([(7.8, -11.6), (20.2, -12), (20.5, .6), (7.8, 1.3)]), 0, 13.3),
         h.part(s.circle(-21.2, -2.5, 4.1), 0, 13.4),                                          # round ends
         h.part(s.circle(20.3, -3.4, 4), 0, 13.4),
         h.part(b(-22.9, -18, -4.9, -.3), 13.4, 14.3, .9, 'hipped'),
         h.part(b(17, 21.8, -5.8, -1.2), 13.4, 14.2, .8, 'hipped'),
         h.part(b(-21.3, -14.4, 1.4, 6.1), 0, 13.3),                                           # old corner blocks at the back
         h.part(b(13.7, 20.6, .6, 5.5), 0, 13.3),
         h.part(b(-21.5, -18.6, -11.8, -10.2), 13.3, 14.6),                                    # raised attics at the front corners
         h.part(b(17.4, 20.3, -12.1, -10.5), 13.3, 14.6),
         h.part(b(-18.2, -4, -6.5, 1.2), 13.3, 16.2, 2, 'hipped'),                             # side roofs
         h.part(b(3.5, 17.4, -7.2, .5), 13.3, 16.2, 2, 'hipped'),
         across(r(middle), 0, 17.3, 2.5, 'gabled'),                                            # middle
         across(b(-4.1, 3.3, -9.8, -1), 14, 18.4, 2.4, 'gabled'),
         across(b(-6.7, 5.3, -14.6, -12.4), 14, 16.2, 1.2, 'round'),                           # pediment: shoulders and arch
         across(b(-4.7, 3.3, -14.6, -12.4), 14, 19.2, 3.6, 'round'),
         across(b(-5, 4.5, 1.3, 14.3), 0, 17, 2.2, 'half-hipped'),                             # stair hall wing at the back
         h.part(b(-14.4, -5, 1.4, 7.4), 0, 11.8),                                              # glass joints
         h.part(b(4.5, 13.7, .6, 7.2), 0, 11.8),
         h.part(b(-20.7, -14.4, 6.1, 7.4), 0, 11.8),
         h.part(b(13.7, 20.4, 5.5, 7.2), 0, 11.8),
         h.part(r([(-21, 7.4), (-5, 7.4), (-5, 14.3), (4.5, 14.3), (4.5, 7.2), (20.7, 7.2), (20.8, 21.7), (-20.8, 22.4)]), 0, 13.2),  # extension
         h.part(b(-20.8, -13.2, 22.3, 26.8), 5.9, 13.2)]                                       # its overhanging box
    for i in range(3):                                                                         # stair on the square
        P.append(h.part(b(-7 - .3 * i, 5.2 + .3 * i, -17.2 - .5 * i, -14), 0, 1.1 - .35 * i))
    return {
        'o': [r([(-21.5, -11.2)] + middle[1:6] + [(-6.7, -14), (-7.6, -14), (-7.6, -18.2), (5.8, -18.2), (5.8, -14), (5.3, -14)] + middle[7:11]
                + [(20.2, -12), (20.3, -7.4), (22.3, -6.9), (23.7, -5.5), (24.3, -3.5), (23.8, -1.5), (22.4, 0), (20.5, .6), (20.8, 21.7),
                   (-13.2, 22.3), (-13.2, 26.8), (-20.8, 26.8), (-21, 6.2), (-21.2, 1.6), (-23.2, 1), (-24.6, -.5), (-25.2, -2.4), (-24.7, -4.4),
                   (-23.3, -5.9), (-21.4, -6.6)])],
        'p': P,
        'v': 168,
        'g': ['....###....',
              '...#####...',
              '#..#####..#',
              '###########',
              '#.##...##.#',
              '####...####',
              '#.#######.#',
              '#.##...##.#',
              '#.##...##.#',
              '####...####',
              '...#####...'],
    }
