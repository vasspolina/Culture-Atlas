"""Perspektivet Museum, Storgata 95, Tromsø: the Mack merchant house (1838), Folkets Hus 1911 to 2001, museum since 2004.

From two photographs of the Storgata corner (Wikimedia Commons, "Perspektivet Museum.JPG" and "Perspektivet Tromso.jpg")
and OpenStreetMap's footprint (way 105949952, "Folkets hus", heritage), which the pin sits on. The photographs show a
two-storey wooden house, eleven bays long on Storgata, under a steep roof with two attic floors: the south end is a full
gable, the north end hipped, and a three-bay wall gable rises over bays four to six from the north. A lower wing stands
behind the south gable. Published: the date and use; the plan comes from the mapped outline (about 21 by 13 m). The
heights are estimates from the photographs: eaves 7.5 m, the wall gable's eaves 10.5 m and ridge 14 m, main ridge
15.5 m, the rear wing 7 m. The small block on the north side is mapped but not seen in any photograph: drawn low.
`along` runs north-north-east up Storgata from the south-west corner; `out` runs east, away from the street.
"""


def draw(h):
    s = h.site(21.3, 69.652273, 18.959007)
    part = h.part
    p = []
    # The house: a gabled roof over the south end, a hipped one over the north end, one ridge at 15.5 m.
    p.append(part(s.box(0, 15, 0, 13.4), 0, 15.5, 8.0, 'gabled'))
    p.append(part(s.box(7, 21.3, 0, 13.4), 0, 15.5, 8.0, 'hipped'))
    # The wall gable on Storgata, flush with the front, its ridge square to the street.
    p.append(part(s.box(9.6, 15.4, 0, 7.0), 0, 14.0, 3.5, 'gabled'))
    # The lower wing behind the south gable.
    p.append(part(s.ring([(-2.8, 10.7), (-2.7, 18.0), (3.2, 18.1), (3.2, 13.4), (0, 13.4), (0, 10.6)]), 0, 7.0))
    # The small mapped block on the north side.
    p.append(part(s.ring([(21.3, 8.7), (23.4, 8.8), (24.2, 7.9), (24.2, 5.5), (23.3, 4.5), (21.3, 4.6)]), 0, 5.0))
    outline = [(7.5, 0.0), (0.0, 0.0), (0.0, 10.6), (-2.8, 10.7), (-2.7, 18.0), (3.2, 18.1), (3.2, 13.4), (21.3, 13.4),
               (21.3, 8.7), (23.4, 8.8), (24.2, 7.9), (24.2, 5.5), (23.3, 4.5), (21.3, 4.6), (21.4, 0.0)]
    o = s.ring(outline)
    # Its mark: the Storgata front, the hipped north end at left, the wall gable, the tall south gable at right.
    mark = ['........#..',
            '.......###.',
            '....#.#####',
            '...########',
            '..#########',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Storgata side, as in the photographs: the camera looks north-east at the front and the gable.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
