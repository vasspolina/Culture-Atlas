"""Sursock Museum, Rue Sursock, Achrafieh, Beirut (villa of Nicolas Ibrahim Sursock, 1912; museum since 1961; restored
and extended underground by Jean-Michel Wilmotte and Jacques Abou Khaled, reopened 2015; repaired after the 2020 port
explosion).

The footprint is OpenStreetMap's (way 478623062, "Sursock Museum"): a block 31 m east to west and 17 m deep, the main
range on the north face with a centre bay that projects 1.6 m, a lower recessed end bay to the east and a recessed end
to the west. The visible building is the white villa only; the galleries added in 2015 are below the forecourt.
Massing is from the Commons photographs of the north front ("Sursock Museum, Beirut, 2017.jpg", "The Sursock Museum
facade.jpg", "Beyrouth Sursock Museum 60.jpg" and 62, "Sursock house.jpg"): a lower floor under the stair landing and
two tall arcaded floors, a flat roof behind a pierced balustrade, the centre bay's parapet raised above the wings, a
small white dome on a square drum at the west rear of the roof, and the double horseshoe stair that climbs from the
forecourt to a landing in front of the centre bay. No heights are published: every height here is estimated from the
photographs, scaled by the centre bay (7.4 m wide in the mapped outline) and a person on the steps: the landing about
4.8 m, the wings' cornice about 15.4 m and balustrade 16.2 m, the centre bay 16.9 m, the dome's top about 21 m.
`along` runs east along the north front from the pin; `out` runs south, into the house, so the front is at out = -10.7.
"""


def draw(h):
    s = h.site(90, 33.892964, 35.516356)
    part = h.part

    def box(e0, e1, n0, n1, base, top, roof=0, shape=''):
        # east and north of the pin in metres; out = -north
        return part(s.box(e0, e1, -n1, -n0), base, top, roof, shape)

    p = []
    # The main range: the wings and the projecting centre bay, behind the forecourt.
    p.append(box(-11.7, 13.0, -4.9, 10.7, 0, 16.2))
    p.append(box(-3.2, 4.2, 10.7, 12.3, 0, 16.9))
    # The raised parapet of the centre bay runs back over the roof as a low attic.
    p.append(box(-3.2, 4.2, 6.0, 10.7, 16.2, 16.9))
    # The west end, set back from the front, and the lower recessed end bay to the east.
    p.append(box(-15.5, -11.7, -4.9, 5.0, 0, 16.2))
    p.append(box(13.0, 15.6, -4.9, 7.4, 0, 14.9))
    # The dome on its square drum at the west rear of the roof.
    p.append(box(-12.6, -7.6, -3.6, 1.4, 16.2, 17.8))
    p.append(part(s.circle(-10.1, 1.1, 2.3), 17.8, 21.0, 3.0, 'dome'))
    # The stair: a landing in front of the centre bay, then two flights that run out sideways and curve forward
    # down to the forecourt, each built as four falling steps.
    p.append(box(-4.4, 5.2, 12.3, 16.4, 0, 4.8))
    mid = 0.4
    for e0, e1, n0, n1, top in ((4.8, 6.8, 12.3, 15.6, 4.0), (6.8, 8.6, 12.3, 16.6, 3.0),
                                (8.6, 10.2, 12.3, 18.0, 1.9), (9.6, 11.8, 18.0, 20.2, 0.8)):
        p.append(box(mid + e0, mid + e1, n0, n1, 0, top))
        p.append(box(mid - e1, mid - e0, n0, n1, 0, top))

    ring = [(-15.5, -4.8), (-15.5, 5.0), (-11.7, 5.0), (-11.7, 10.7), (-3.2, 10.7), (-3.2, 12.3), (4.2, 12.3),
            (4.2, 10.7), (13.0, 10.7), (13.0, 7.4), (15.6, 7.4), (15.6, -4.9)]
    o = s.ring([(e, -n) for e, n in ring])
    # Its mark: the white front with its two rows of arcaded windows, the dome behind, and the horseshoe stair.
    mark = ['........##.',
            '...#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..##.#.##..',
            '.##..#..##.',
            '##...#...##']
    # Seen from the forecourt on Rue Sursock: the camera looks south at the north front.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
