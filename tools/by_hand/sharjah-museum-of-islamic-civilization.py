"""Sharjah Museum of Islamic Civilization, Corniche Street, Al Majarrah, Sharjah (built 1987 as Souq al-Majarra,
museum since 2008; architect not published).

Sources: OpenStreetMap way 502129798 (the outline, used as it is), Esri World Imagery seen from above, and photographs
on Wikimedia Commons: the north-west front ("Sharjah Museum of Islamic Civilisation north-west facade
(22025908913).jpg"), the street front with people and cars for scale ("Sharjah Islamic Civilization Museum.png"), two
views from towers on the landward side ("Музей Ислама.JPG", "Вид на залив и музей Ислама в вечернее время.JPG") and
the interior. Published: the length (about 200 m; the outline gives 195 m plus the end porches) and two storeys.
Estimated from the photographs: the walls about 10 m to the top of the frieze, the porches a little higher, the green
barrel vault over the central gallery about 9 m wide rising to about 14 m, and the gold dome about 17 m across (measured
from above) on a tiled drum over a square base, its top at about 27 m. The small skylights in rows on the flat roof
either side of the vault are left out.

`along` runs north-east along the Corniche, `out` runs square to it towards the south-east (away from the water); the
long walls stand at out = -14.2 (the water side) and 14.2, the building from along = -102.8 to 100.7, the dome at -0.6.
"""


def draw(h):
    s = h.site(35.3, 25.36489, 55.38926)
    part = h.part
    box = s.box
    p = []
    ca = -0.6                                   # the crossing, under the dome
    # The long two-storey souq block, its walls topped by the tiled frieze.
    p.append(part(box(-98.0, 96.6, -14.2, 14.2), 0, 10.0))
    # The gate porches in the middle of each long front, with the arched portal.
    p.append(part(box(-5.1, 3.9, -19.0, -14.2), 0, 11.0))
    p.append(part(box(-5.1, 3.9, 14.2, 19.2), 0, 11.0))
    # The porches at the two ends.
    p.append(part(box(96.6, 100.7, -4.2, 4.1), 0, 11.0))
    p.append(part(box(-102.8, -98.0, -4.2, 4.1), 0, 11.0))
    # Corner piers of the middle porches, rising a little above them.
    for a in (-5.1, 2.3):
        for o0, o1 in ((-19.0, -17.4), (17.6, 19.2)):
            p.append(part(box(a, a + 1.6, o0, o1), 11.0, 12.4))
    # The green barrel vaults over the central gallery, one each side of the crossing.
    p.append(part(box(ca + 9.0, 95.0, -4.5, 4.5), 9.5, 14.0, 4.5, 'round'))
    p.append(part(box(-96.4, ca - 9.0, -4.5, 4.5), 9.5, 14.0, 4.5, 'round'))
    # The crossing: a square base above the roof, the tiled drum, the gold dome and its finial.
    p.append(part(box(ca - 9.0, ca + 9.0, -9.0, 9.0), 0, 13.5))
    p.append(part(s.circle(ca, 0, 7.8), 13.5, 18.3))
    p.append(part(s.circle(ca, 0, 8.5), 18.3, 27.0, 8.7, 'dome'))
    p.append(part(s.circle(ca, 0, 0.5, 8), 27.0, 29.0, 2.0, 'cone'))
    outline = [(96.5, 14.0), (96.5, 3.9), (100.7, 3.9), (100.7, -4.5), (96.7, -4.5), (96.7, -14.5), (3.8, -14.5),
               (3.8, -19.0), (-5.1, -19.0), (-5.1, -14.1), (-97.9, -14.1), (-97.9, -4.1), (-102.8, -4.1),
               (-102.8, 4.3), (-98.0, 4.3), (-98.0, 14.3), (-5.2, 14.3), (-5.2, 19.2), (3.9, 19.2), (3.9, 14.0)]
    o = s.ring(outline)
    # Its mark: the gold dome on its drum over the long arcaded front.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Corniche, as in the photographs of the north-west front: the camera looks south-east.
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
