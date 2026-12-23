"""Telfair Academy, 121 Barnard Street, Savannah (William Jay, 1818-20; museum wing by Detlef Lienau with Carl Brandt, 1883-86).

The record is Telfair Museums, which has three buildings: the Telfair Academy, the Owens-Thomas House and the
Jepson Center (Moshe Safdie, 2006, across York Street to the south). The pin and the record's address (121 Barnard
Street) are the Academy, so only the Academy is drawn.

Sources: the facade photographs on Wikimedia Commons ("Savannah,_GA_USA_Telfair_Academy.JPG", 2015, straight on; and
"Telfair_Academy,_Savannah,_GA,_US,_2018.jpg", from the south-east corner), the Wikipedia article and telfair.org
(two-storey stuccoed brick house on the west side of Telfair Square; a projecting four-column composite portico
reached by side stairs; five statues on pedestals in front; a rear annex of 1883-86 with the Rotunda and Sculpture
Galleries). The footprint is OpenStreetMap's (way 130209226), 21 m along Barnard Street and 46 m deep. No published
heights: the raised basement (2 m), the cornice (12.5 m), the attic with the inscription (15 m, its middle raised to
15.7 m), the portico (to 8 m, 3.2 m deep), the depth of the Jay house (24 m) and the height of the rear annex (11 m,
with a skylight over the rotunda) are estimated from the photographs and the storey count.

`along` runs north up Barnard Street along the facade, from the south-east corner (along 0) to the north-east
(along 21); `out` runs east toward the square: the facade is at out = 0 and the back of the annex at out = -46.
"""


def draw(h):
    s = h.site(17, 32.0787846, -81.0950826)
    part = h.part
    p = []
    # The Jay house: two storeys over a raised basement, with the attic storey that carries the inscription.
    p.append(part(s.box(0, 21, -24, 0), 0, 12.5))
    p.append(part(s.box(0.3, 20.7, -23.7, -0.3), 12.5, 15.0))
    p.append(part(s.box(5.5, 15.5, -2.5, -0.3), 15.0, 15.7))
    p.append(part(s.box(1.5, 19.5, -22.5, -2.5), 15.0, 15.6, 0.6, 'hipped'))
    # Lienau's annex behind it: the Rotunda and Sculpture Galleries, lit from above.
    p.append(part(s.box(0.2, 20.9, -45.9, -24), 0, 11.0))
    p.append(part(s.box(3, 18, -43, -27), 11.0, 12.0, 1.0, 'hipped'))
    p.append(part(s.circle(10.5, -33.5, 4.0, 16), 11.0, 13.5, 1.5, 'dome'))
    # The portico: podium with side stairs, four columns and the entablature at the first floor.
    a0, a1 = 6.0, 15.0
    p.append(part(s.box(a0 - 1.8, a1 + 1.8, 0, 3.4), 0, 1.0))
    p.append(part(s.box(a0, a1, 0, 3.2), 1.0, 2.0))
    for a in (a0 + 0.6, a0 + 3.2, a1 - 3.2, a1 - 0.6):
        p.append(part(s.circle(a, 2.6, 0.38, 12), 2.0, 7.0))
    p.append(part(s.box(a0, a1, 0, 3.2), 7.0, 8.0))
    # The five statues on their pedestals along the front.
    for a in (0.8, a0 - 0.5, 10.5, a1 + 0.5, 20.2):
        p.append(part(s.box(a - 0.6, a + 0.6, 3.6 if 4 < a < 17 else 1.5, (3.6 if 4 < a < 17 else 1.5) + 1.2), 0, 2.0))
        p.append(part(s.circle(a, (4.2 if 4 < a < 17 else 2.1), 0.35, 10), 2.0, 4.2))
    return {
        'o': [s.ring([(0, 0), (20.85, 0.08), (21.03, -45.86), (0.18, -45.94)])],
        'p': p,
        'v': 287,
        'g': [
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '#.#.....#.#',
            '#...###...#',
            '#..#####..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########',
        ],
    }
