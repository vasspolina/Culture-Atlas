"""Museum Morsbroich, Leverkusen (Schloss Morsbroich: maison de plaisance for the Teutonic Order, 1774 to 1775; end wings
by Hermann Otto Pflaume, 1885 to 1887; restored by O. M. Ungers' office, 1981 to 1984).

There is no mapped file for this record, and its pin stands on the bus stop on Gustav-Heinemann-Strasse, about 185 m
west-south-west of the house. OpenStreetMap (API, December 2026) outlines the house well (way 37098997, "Schloss
Morsbroich", 46 by 21 m) and the two curved ranges of the Vorburg (Remisen, ways 37099014 and 37099015) that close the
court on the moated island to the west, but gives them no heights. The outlines are kept here; the shape comes from the
1976 survey plan of the ground floor (Wikimedia Commons, "Schloss Morsboich, Grundriss Erdgeschoss.jpg": the 1775 core
with its polygonal garden salon, the two Pflaume wings that stand forward of it on both fronts as end pavilions) and from
photographs on Wikimedia Commons: the court front in full ("Schloss Morsborich Panorama.jpg"), the steps and the court
front at an angle, the end of the south wing, and the Remisen across the fountain court.

Nothing on the heights is published. Estimated from the panorama (the 46 m front gives the scale): a raised basement and
two storeys to the cornice at about 10.5 m, a slate mansard over the whole to about 16 m, the pavilions' own mansards
a little higher, a pedimented gable of three bays over the middle of the court front to about 14.5 m. The garden salon's
roof (not seen in any photograph) is taken as a hip to 14.5 m. The Remisen are one storey under steep roofs: eaves about
3.5 m, ridges about 8.2 m (estimated from the photograph across the fountain).

`along` runs south-south-east along the court front, from the north pavilion to the south one; `out` runs
west-south-west, from the garden front (out = -8) through the house to the court front (out = 10.5 to 13) and on across
the court (the fountain at out of about 45) to the Remisen (out = 50 to 84).
"""

HOUSE = [[7.0330268, 51.036152], [7.0330679, 51.0360673], [7.033102, 51.0360738], [7.0331557, 51.035963],
         [7.0332075, 51.0358562], [7.033174, 51.0358498], [7.0332154, 51.0357643], [7.0335027, 51.0358194],
         [7.0334622, 51.035903], [7.0334084, 51.0358927], [7.0333723, 51.0359672], [7.033418, 51.035976],
         [7.0334287, 51.0359878], [7.033401, 51.0360421], [7.0333784, 51.036049], [7.0333344, 51.0360405],
         [7.0333, 51.0361115], [7.0333557, 51.0361221], [7.0333146, 51.0362071], [7.0330268, 51.036152]]
REMISE_S = [[7.0322655, 51.0357316], [7.0326666, 51.0354899], [7.0330373, 51.0354959], [7.0333149, 51.0355279],
            [7.0333444, 51.0354415], [7.0330333, 51.0354065], [7.0326196, 51.0354014], [7.0321776, 51.0356721],
            [7.0321392, 51.0357185], [7.0321272, 51.0357405], [7.0322487, 51.0357627], [7.0322655, 51.0357316]]
REMISE_N = [[7.0322259, 51.0358066], [7.0321052, 51.0357842], [7.0320936, 51.0358105], [7.0320828, 51.0358615],
            [7.0321546, 51.0360648], [7.0321716, 51.0360912], [7.0323071, 51.0362219], [7.0325395, 51.0363376],
            [7.0328482, 51.036464], [7.0328839, 51.0363881], [7.0327649, 51.0363396], [7.0326209, 51.036279],
            [7.0325028, 51.0362215], [7.0324157, 51.0361781], [7.0322789, 51.0360444], [7.0322122, 51.0358413],
            [7.0322259, 51.0358066]]


def draw(h):
    s = h.site(163.2, 51.03599, 7.03330)
    part = h.part
    p = []
    CORNICE = 10.5
    # The 1775 core between the wings, under its mansard.
    p.append(part(s.box(-12.9, 12.5, -4.0, 10.5), 0, 16.0, 16.0 - CORNICE, 'mansard'))
    # The garden salon, an octagon's half standing out from the garden front.
    p.append(part(s.ring([(-4.7, -4.0), (3.9, -4.0), (3.9, -7.5), (2.8, -8.6), (-3.5, -8.5), (-4.7, -7.2)]),
                  0, 14.5, 14.5 - CORNICE, 'hipped'))
    # The pedimented gable over the three middle bays of the court front; its ridge runs into the roof.
    p.append(part(s.box(-4.8, 4.2, 1.0, 10.5), CORNICE, 14.5, 4.0, 'gabled'))
    # Pflaume's two wings, the end pavilions, forward of the core on both fronts.
    p.append(part(s.box(-22.8, -12.9, -8.0, 13.1), 0, 16.5, 16.5 - CORNICE, 'mansard'))
    p.append(part(s.box(12.5, 22.3, -8.1, 13.0), 0, 16.5, 16.5 - CORNICE, 'mansard'))
    # The steps up to the door in the middle of the court front.
    p.append(part(s.box(-3.0, 2.4, 10.5, 14.0), 0, 1.2))

    # The Remisen of the Vorburg, closing the court on the west in two curved ranges, each drawn as straight lengths.
    EAVE, RIDGE = 3.5, 8.2

    def remise(pts):
        p.append(part(s.ring(pts), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # South range: from the gate round to its end by the house.
    remise([(9.5, 74.2), (13.1, 73.8), (18.3, 81.1), (10.2, 83.0)])
    remise([(13.1, 73.8), (45.1, 51.7), (54.1, 56.9), (18.3, 81.1)])
    remise([(45.1, 51.7), (49.7, 26.1), (59.3, 28.4), (54.1, 56.9)])
    remise([(49.7, 26.1), (50.1, 6.4), (59.9, 6.3), (59.3, 28.4)])
    # North range, the same way round.
    remise([(0.4, 75.0), (4.4, 74.8), (5.1, 83.6), (-3.6, 83.4)])
    remise([(0.4, 75.0), (-20.8, 65.8), (-27.4, 72.1), (-3.6, 83.4)])
    remise([(-20.8, 65.8), (-33.5, 53.5), (-39.8, 59.9), (-27.4, 72.1)])
    remise([(-33.5, 53.5), (-41.6, 37.1), (-49.1, 41.4), (-39.8, 59.9)])
    remise([(-41.6, 37.1), (-49.8, 16.7), (-58.6, 17.4), (-49.1, 41.4)])

    # Its mark: the court front, the two pavilion roofs and the pediment between them.
    mark = ['##...#...##',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the fountain court, as in the panorama: the camera looks east-north-east at the court front.
    return {'o': [HOUSE, REMISE_S, REMISE_N], 'p': p, 'v': 73, 'g': mark}
