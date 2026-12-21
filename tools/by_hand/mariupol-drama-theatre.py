"""Mariupol Drama Theatre (Donetsk Academic Regional Drama Theatre), Theatre Square, Mariupol, as built in 1956-1960
(architects O. Krylov and O. Malyshenko; opened 2 November 1960) and as it stood until 16 March 2022.

State now: a Russian bomb hit the theatre on 16 March 2022 while civilians sheltered in it, and the middle of the
building, the auditorium and stage under the fly tower, fell in. Under occupation the remains were pulled down in
December 2022 and a new theatre was built on the site, largely from scratch, by a St Petersburg contractor from 2023. It
copies the old exterior and was opened on 28 December 2025 (Ukrainian Wikipedia; The Moscow Times; Bellingcat). This
drawing shows the 1960 building, which the copy follows on the outside.

Sources: the drone views from Theatre Square and from the park of April 2021 (Wikimedia Commons,
"Донецький академічний обласний драматичний театр.jpg" and "..._4.jpg"), the Wikipedia articles (English and
Ukrainian: a front of grey Inkerman stone, a gallery of four composite columns, a pediment with a sculpture group), and
OpenStreetMap's way 1041142766 and its parts (portico columns, a 14 m body with a gabled roof to 18 m, a stage block of
15-27 m), whose footprint matches the photographs. Published: the four columns, the pediment, the 1960 date. Estimated
from the photographs and the mapped heights: the 14 m cornice, the 18 m ridge, the fly tower in two tiers to 22 and 27 m,
the 11 m columns. The record's pin (47.097, 37.551) is rounded and lies about 200 m to the north-east, on an apartment
block on Kuindzhi Street; the theatre stands at 47.09604, 37.54857.

`along` runs from the portico on Theatre Square (west-north-west) back to the stage end on the park (east-south-east);
`out` runs square to it, toward the south-south-west. The front is at along = -36.6, the back at about 39.7.
"""

OUTLINE = [[37.5480621, 47.0960032], [37.5480843, 47.0960533], [37.5481871, 47.0962841], [37.5485055, 47.0962184],
           [37.5486264, 47.0961935], [37.5486436, 47.096232], [37.5491443, 47.0961287], [37.5491318, 47.0961007],
           [37.5489992, 47.0958026], [37.5489853, 47.0957714], [37.5484845, 47.0958747], [37.5485014, 47.0959126],
           [37.5480621, 47.0960032]]


def draw(h):
    s = h.site(108.5, 47.09604, 37.54857)
    part = h.part
    p = []
    fa, ba = -36.6, -29.6           # the front of the portico, and the wall behind its columns
    # The front half of the house: the solid end bays either side of the portico and the body behind it, to the cornice.
    p.append(part(s.box(fa, -2, -16.8, -10.2), 0, 14.0))
    p.append(part(s.box(fa, -2, 10.9, 16.8), 0, 14.0))
    p.append(part(s.box(ba, -2, -10.2, 10.9), 0, 14.0))
    # The four composite columns on the square, and the entablature they carry.
    for o in (-7.6, -2.5, 2.6, 7.7):
        p.append(part(s.circle(fa + 1.2, o, 0.75, 16), 0, 11.0))
    p.append(part(s.box(fa, ba, -10.2, 10.9), 11.0, 14.0))
    # The low gabled roof that ends in the pediment over the whole front.
    p.append(part(s.box(fa, 6, -16.8, 16.8), 14.0, 18.0, 4.0, 'gabled'))
    # The wider back half, round the auditorium and stage, under a hipped roof.
    p.append(part(s.box(-2, 39.7, -23.6, 18.4), 0, 14.0))
    p.append(part(s.box(-2, 39.7, -23.6, 18.4), 14.0, 17.5, 3.5, 'hipped'))
    # The fly tower over the stage: a box with a balustraded top, and a narrower upper tier with a red hipped roof.
    p.append(part(s.box(4.8, 24.5, -15.0, 11.0), 14.0, 22.0))
    p.append(part(s.box(9.0, 24.5, -12.0, 8.0), 22.0, 27.0, 2.5, 'hipped'))
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen as in the drone view from Theatre Square: the camera looks east-north-east at the portico and the south flank.
    return {'o': [OUTLINE], 'p': p, 'v': 80, 'g': mark}
