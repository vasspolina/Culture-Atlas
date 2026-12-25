"""15 July Democracy Museum (15 Temmuz Demokrasi Şehitleri Müzesi), Beştepe, Ankara (Ministry of Culture; opened 15 July 2021).

The museum is built almost wholly underground (OpenStreetMap: two underground levels, a long outline across the
valley); the one part above ground is the elliptical dome over the "Democracy Watches" hall, published as 57 by 75 m
(Küre Ansiklopedi; Yeni Ankara). Sources: those dimensions; the ministry renderings published in 2018 (memurlar.net),
which show a white egg-shaped shell lapped over a lower glazed lattice lobe; Esri World Imagery of the site, which shows
the dome built as rendered, its long axis running north-north-west to south-south-east, the glazed lobe on the
south-east rim, a pale flat-roofed block at its north-east shoulder where the path arrives, and a teardrop of paving
round it (paving, not drawn). OpenStreetMap maps the dome as a ring (way 1044561892) that the imagery confirms; its
middle is about 88 m north-north-west of the pin, which sits over the underground galleries. Heights are estimates
from the renderings: the white shell about 23 m, the glazed lobe about 15 m, the block 5 m. No architect is published.
`along` runs down the long axis from north-north-west to south-south-east (bearing 160); `out` runs square to it,
to the west-south-west.
"""
import math


def draw(h):
    s = h.site(160, 39.929690, 32.803395)     # the dome's middle
    part = h.part

    def ellipse(a, o, ra, ro, n=40):
        return s.ring([(a + ra * math.cos(2 * math.pi * i / n), o + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])

    p = []
    # The glazed lobe: the dome's full published footprint, 75 by 57 m, low, its lattice showing on the south-east rim.
    p.append(part(ellipse(0, 0, 37.5, 28.5), 0, 15.0, 15.0, 'dome'))
    # The white shell: an egg lapped over the lobe from the north-north-west, leaving the glass free at the south end.
    p.append(part(ellipse(-6.5, 0, 31.0, 27.5), 0, 23.0, 23.0, 'dome'))
    # The flat-roofed block at the north-east shoulder, where the path from the north reaches the dome (from the imagery).
    k = s.k
    def pt(e, n):
        return s.of([round(32.8038182 + e / k, 6), round(39.928939 + n / 111320, 6)])
    corners = [pt(-38.0, 137.5), pt(-9.5, 123.5), pt(-14.5, 115.0), pt(-42.5, 128.5)]
    p.append(part(s.ring(corners), 0, 5.0))
    o = [ellipse(0, 0, 37.5, 28.5), s.ring(corners)]
    # Its mark: the egg-shaped shell over the low glass lobe with its lattice.
    mark = ['...#####...',
            '.##.....##.',
            '#.........#',
            '#.........#',
            '#...######.',
            '#.##.#.#.#.',
            '##.#.#.#.##',
            '###########']
    # The glazed lobe faces south-east: the camera looks north-west at it.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
