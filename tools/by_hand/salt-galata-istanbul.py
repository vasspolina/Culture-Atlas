"""SALT Galata, the former head office of the Imperial Ottoman Bank, Bankalar Caddesi 11, Karakoy (Alexandre Vallaury,
opened 1892; the bank's head office until 1999; converted for SALT by Mimarlar Tasarim / Han Tumertekin, opened 2011).
The record also names SALT Beyoglu on Istiklal Caddesi, about 1 km to the north; its pin stands on SALT Galata, and
only that building is drawn here.

The bank was built as one half of a twin block: the western half, mapped in OpenStreetMap as "Merkez Bankasi", was
built for the Tobacco Regie and shares the long neoclassical front on Bankalar Caddesi and the party wall at
along = 0. Only the bank's half is drawn. Its front to the street faces north-north-east and is the side it is known
from: two storeys of heavy rustication, two storeys of engaged columns with pedimented windows, an attic with brackets
and a deep cornice. The back faces the Golden Horn and stands taller, as the ground falls away to the south; Vallaury
gave it an Ottoman-revival front with deep eaves and a belvedere (engraving in L'Illustration, 1896), but that side was
rebuilt in the 1960s and the belvedere no longer shows on the roof, so it is left out.

Sources: the photograph "Ottoman_Banks_Archives_and_Research_Centre.jpg" (the street front), the Sebah & Joaillier view
of the street in the 1920s and street views of 2012, 2016 and 2023 (Wikimedia Commons); the 1896 engraving; Esri
satellite imagery (one low-pitched roof over both halves, with a long glazed roof light over the banking hall);
OpenStreetMap way 165520904 (name "SALT Galata", old_name "Osmanli Bankasi") for the outline, which matches the roof.
Published: the architect, the dates and the two styles of the fronts. Estimated from the photographs, counting
storeys: rusticated base 10 m, columns to 20 m, attic and cornice to 24.5 m, roof ridge 27.5 m. All heights are from
the street; the extra storeys on the falling ground at the back are not drawn.

`along` runs east-south-east (bearing 113.5) along Bankalar Caddesi from the party wall with the Regie half;
`out` runs south-south-west, from the street front (out = 0) back towards the Golden Horn (out = 28.5). The origin
is the mapped north-west corner. The pin stands on the building, 7 m behind the street front.
"""

BASE = 10.0      # top of the rusticated base
COLS = 20.0      # top of the columns
ATTIC = 23.6     # top of the attic, under the cornice
CORNICE = 24.5
RIDGE = 27.5


def draw(h):
    s = h.site(113.5, 41.0239709, 28.9733753)
    part = h.part
    outline = [[28.9733753, 41.0239709], [28.9736755, 41.0238746], [28.9735383, 41.0236341], [28.973482, 41.0236537],
               [28.9732356, 41.0237399], [28.9733753, 41.0239709]]
    body = s.ring([(0, 0), (27.4, -0.2), (27.5, 28.9), (-0.5, 28.3)])
    p = []
    # The block, to the attic's top.
    p.append(part(body, 0, ATTIC))
    # The street front: a plinth, the belt over the rustication, the columns and the cornice (front and east side).
    p.append(part(s.box(0, 27.4, -0.6, 1.0), 0, 1.2))
    p.append(part(s.box(0, 27.4, -0.5, 1.0), BASE - 0.6, BASE + 0.3))
    for a in (1.2, 4.2, 9.2, 12.2, 15.2, 18.2, 23.2, 26.2):
        p.append(part(s.box(a - 0.45, a + 0.45, -0.7, 0.2), BASE + 0.3, COLS))
    p.append(part(s.box(0, 27.4, -0.5, 1.0), COLS, COLS + 0.6))
    p.append(part(s.ring([(0, -1.0), (28.3, -1.2), (28.4, 28.9), (27.5, 28.9), (27.4, 1.0), (0, 1.0)]),
                  ATTIC, CORNICE))
    # The roof, low and hipped, behind the cornice; the long roof light over the banking hall.
    p.append(part(s.ring([(0, 0.6), (26.8, 0.4), (26.9, 28.3), (-0.5, 27.8)]), CORNICE, RIDGE, RIDGE - CORNICE,
                  'hipped'))
    p.append(part(s.box(6.0, 19.5, 10.0, 19.0), CORNICE, RIDGE + 0.6, 1.4, 'gabled'))
    return {
        'o': [outline],
        'p': p,
        'v': 203,
        'g': [
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
            "#.##.#.##.#",
            "###########",
            "#.##...##.#",
            "#.##...##.#",
            "###########",
        ],
    }
