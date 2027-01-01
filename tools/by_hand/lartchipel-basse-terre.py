"""L'Artchipel, scène nationale de la Guadeloupe, boulevard Félix Eboué, Basse-Terre: a round hall clad in grey
slate-coloured panels with red seams, its rim cut on a slant, behind a low pale range that holds the foyer and the
Salle Jenny Alpha on its south side. Opened in 1996; under repair in stages since 2021 and still in use (outremers360, rci.fm).

Sources: OpenStreetMap's outlines (ways 925963461 and 925963462, the two rings of the hall, and 925963464 to 925963466,
the low range); IGN's aerial view and its LiDAR HD heights above ground, read in this frame; photographs on the pages
of aleou.fr, 971.agendaculturel.fr, 100gwada.com and karibinfo.com, all captioned L'Artchipel, which show the drum,
the wavy red canopies of the forecourt and the low range with the sign of the Salle Jenny Alpha.
Measured: the plan (OpenStreetMap) and every height (IGN LiDAR HD): the hall's flat roof 11.5 m; its outer wall from
8.5 m on the east to 14 m on the west; the low range 5 to 7 m.
Left out: the canopies on red posts over the forecourt, and the two long ranges east and west of the low range, which
no photograph seen ties to the theatre.
`along` runs north and `out` east.
"""
import math


def draw(h):
    s = h.site(0)
    part = h.part
    ca, co, ri, ro = 10.5, -5.7, 17.3, 21.8
    p = [part(s.circle(ca, co, ri, 48), 0, 11.5)]
    n = 16                                          # the outer wall in steps: highest toward the west
    for i in range(n):
        d0, d1 = 360 / n * i, 360 / n * (i + 1)
        top = 11.25 + 2.75 * math.cos(math.radians((d0 + d1) / 2 - 270))
        p.append(part(s.arc(ca, co, ri - 0.3, ro, d0, d1, 4), 0, round(top, 1)))
    p.append(part(s.ring([(-17.2, -11.5), (-11.4, -11.8), (-9.0, -5.7), (-11.6, 1.2), (-17.2, 1.2)]), 0, 7.0))   # the foyer
    p.append(part(s.ring([(-13.9, 1.2), (-9.5, 1.2), (-10.6, 27.7), (-11.7, 29.0), (-13.4, 23.7)]), 0, 5.0))
    p.append(part(s.ring([(-14.2, -11.7), (-14.3, -29.3), (-11.4, -26.9), (-10.0, -11.8)]), 0, 5.0))
    o = [(ca + ro * math.cos(math.radians(a)), co + ro * math.sin(math.radians(a))) for a in range(-150, 151, 10)]
    o += [(-10.6, 27.7), (-11.7, 29.0), (-13.4, 23.7), (-13.9, 1.2), (-17.2, 1.2), (-17.2, -11.5), (-14.2, -11.7), (-14.3, -29.3), (-11.4, -26.9)]
    mark = ['..####.....',
            '.########..',
            '.##########',
            '.#.#.#.#.##',
            '.#.#.#.#.##',
            '.#.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': mark}
