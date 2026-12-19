"""National Museum of American History (Smithsonian), 1300 Constitution Avenue NW, Washington (McKim, Mead & White,
Walker O. Cain lead designer; opened 1964 as the Museum of History and Technology; renovated by Skidmore, Owings & Merrill
2006 to 2008 and 2012 to 2017).

From the aerial view from the Washington Monument (Wikimedia Commons, "Aerial view of National Museum of American
History.jpg"), the frontal view of the south front from Madison Drive ("National Museum of American History - 2026
(55256384290).jpg") and the north entrance on Constitution Avenue ("Nat. Museum of American History, Washington, D.C.
IMG 4758.JPG"): a long marble box under an overhanging cornice band, its Mall front cut into ten projecting piers and
nine recessed panels of equal width (about 7.9 m each, counted in the aerial view); a set-back top storey with a band of
windows; a narrower box on top of that; a broad podium that carries the Constitution Avenue entrance storey on the north,
with a planted terrace on its roof, and a low terrace at Mall level on the south.
Plan positions are OpenStreetMap's (way 445808462, 150 by 66 m, taken as the cornice outline; the top storey, the top box
and the podium are its building:parts 445808463, 445808461 and 445808464), which match the aerial view. No heights are
published. Estimated from the two south photographs: the walls 15.5 to 16.5 m above the Mall terrace, the top storey
about 4.5 m above the cornice, the top box about 4.5 m above that; the Mall lies about one storey above Constitution
Avenue, which a flat map cannot show, so the ground here is Constitution Avenue, the cornice is put at 20 m (OpenStreetMap
20.5 m) and the south terrace at 1 m. The walls are set 1.5 m inside the cornice (the band overhangs the corner piers in
both south photographs), the recessed panels a further 1.2 m. The small white roof structure in front of the top box is
estimated from the aerial view.
`along` runs east along Constitution Avenue (bearing 89.2), `out` runs south toward the Mall; the pin is at the origin,
inside the building.
"""


def draw(h):
    s = h.site(89.2, 38.89124, -77.030021)
    part = h.part
    a0, a1 = -74.8, 75.3          # cornice ends
    n0, s0 = -31.5, 35.0          # cornice north and south edges
    inset = 1.5
    wa0, wa1, wn, ws = a0 + inset, a1 - inset, n0 + inset, s0 - inset
    recess = 1.2
    p = []
    # The podium: on the north the Constitution Avenue entrance storey (terrace on its roof); elsewhere the low terrace.
    p.append(part(s.ring([(-88.9, -44.5), (-59.5, -44.6), (-59.5, -40.6), (58.1, -41.1), (58.1, -45.5), (87.3, -45.4),
                          (87.4, -29.0), (-88.9, -29.0)]), 0, 6.0))
    p.append(part(s.ring([(-88.9, -29.0), (87.4, -29.0), (87.6, 47.9), (75.3, 47.9), (75.2, 52.9), (-76.3, 53.1),
                          (-76.4, 48.3), (-88.8, 48.4)]), 0, 1.0))
    # The marble box, its south face at the recessed panels.
    top_wall = 18.6
    p.append(part(s.box(wa0, wa1, wn, ws - recess), 0, top_wall))
    # Ten piers on the Mall front, nineteen equal bays from end to end.
    bay = (wa1 - wa0) / 19
    for i in range(0, 19, 2):
        p.append(part(s.box(wa0 + i * bay, wa0 + (i + 1) * bay, ws - recess - 0.2, ws), 0, top_wall))
    # The cornice band and roof deck, overhanging the walls on every side.
    p.append(part(s.box(a0, a1, n0, s0), top_wall, 20.0))
    # The set-back top storey with its band of windows.
    p.append(part(s.box(-60.7, 62.8, -20.9, 25.7), 20.0, 24.5))
    # The narrower box on top, and the small structure in front of it.
    p.append(part(s.box(-46.7, 48.0, -5.4, 10.7), 24.5, 29.0))
    p.append(part(s.box(-6.0, 6.0, 10.7, 19.0), 24.5, 27.5))
    # The ground it covers: the podium.
    o = s.ring([(-88.9, -44.5), (-59.5, -44.6), (-59.5, -40.6), (58.1, -41.1), (58.1, -45.5), (87.3, -45.4),
                (87.6, 47.9), (75.3, 47.9), (75.2, 52.9), (-76.3, 53.1), (-76.4, 48.3), (-88.8, 48.4)])
    # Its mark: the Mall front, piers under the cornice band, the top storey and box above.
    mark = ['...#####...',
            '..#######..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the Mall, as in the photographs: the camera looks north at the south front.
    return {'o': [o], 'p': p, 'v': 359, 'g': mark}
