"""Kunsthal Gent, in the Caermersklooster, the former friary of the Calced Carmelites between the Lange Steenstraat and
the Vrouwebroersstraat, Ghent. The church's first nave was consecrated in 1329; the choir with its five-sided closure is
of the first quarter of the 15th century, the second nave and the row of side chapels of about 1518; restored 1926 and
1936. The old friary (Oud Pand) round the first cloister is of the 14th to 18th centuries. The city took back the
church and the Oud Huis in 2018 and Kunsthal Gent opened there in January 2019.

Sources: the inventory of Onroerend Erfgoed (erfgoedobject 26093): a pseudo-basilican church of a main nave, a
narrower second nave and a third aisle of six chapels under a lean-to roof; the choir in line with the main nave,
two bays and a five-sided closure, facing north-east; an octagonal corner turret on the front gable; the Oud Pand as
four wings round an irregular court, the wing on the Vrouwebroersstraat of two storeys over a vaulted cellar, with an
octagonal stair tower in its corner, the north-west wing a gallery with an upper floor, the south-east wing the old
kitchen. Photographs on Wikimedia Commons (category Caermersklooster): the church from the Lange Steenstraat (1970s
and 2000s), its front gable and turret from the Vrouwebroersstraat, and the cloister court with the stair tower.
Esri World Imagery for the roofs. OpenStreetMap: the church (way 493490090, Vrouwebroersstraat 6) and the Oud Pand
(relation 7245170, with the court and a narrow light well as inner rings) give the plan; it maps no heights.

Published: the plan, from the mapped outlines. Estimated from the photographs: the church's eaves at 12 m and ridge
at 23 m (a roof of about 57 degrees on a 14.4 m nave), the corner turret to 26 m, the second nave at 10 and 17 m, the
chapels' lean-to at 6 to 9 m, the friary wings at 9 to 9.5 m eaves and 14 to 16 m ridges, the stair tower 14 m. The
wing between the two courts is drawn as the one roof the aerial view shows, so it takes in the south-west wing of the
18th-century Nieuw Pand; the rest of the Nieuw Pand (social housing) and the outbuildings against the choir are left
out.

`along` runs north-east (bearing 45.9) along the church's wall on the Lange Steenstraat, from the front gable's
corner on the Vrouwebroersstraat; `out` runs south-east, down the Vrouwebroersstraat, towards the Plotersgracht. The
pin stands on the church's main nave.
"""

EAVES, RIDGE = 12.0, 23.0     # the church's main nave and choir


def draw(h):
    s = h.site(45.9, 51.0587445, 3.7216368)
    part = h.part
    p = []
    # The church: main nave, choir (a little narrower) and the five-sided closure.
    p.append(part(s.box(0, 34.0, 0, 14.4), 0, RIDGE, RIDGE - EAVES, 'gabled'))
    p.append(part(s.box(33.8, 43.2, 0, 13.0), 0, RIDGE - 0.4, RIDGE - 0.4 - EAVES, 'gabled'))
    p.append(part(s.ring([(43.0, 0.0), (46.3, 0.7), (49.3, 3.6), (49.4, 8.6), (47.1, 11.6), (43.0, 13.0)]),
                  0, RIDGE - 1.0, RIDGE - 1.0 - EAVES, 'pyramidal'))
    # The octagonal turret on the front gable's corner to the Lange Steenstraat, with its slate spire.
    p.append(part(s.circle(0.9, 0.9, 1.9, 8), 0, 26.0, 7.0, 'pyramidal'))
    # The second nave, with its own lower gable on the street, and the row of chapels under a lean-to.
    p.append(part(s.box(0, 33.8, 14.4, 21.0), 0, 17.0, 7.0, 'gabled'))
    p.append(part(s.box(0, 33.8, 21.0, 24.3), 0, 9.0, 3.0, 'skillion'))
    # The two-bay room between the chapels and the friary, on the Vrouwebroersstraat.
    p.append(part(s.box(0, 5.3, 24.3, 29.4), 0, 13.0, 4.0, 'gabled'))
    # The Oud Pand round the first cloister: the wing on the Vrouwebroersstraat (refectory over a cellar, library).
    p.append(part(s.ring([(0, 29.4), (12.8, 29.4), (12.8, 72.6), (0, 75.9)]), 0, 16.0, 6.5, 'gabled'))
    # The north-west wing, a gallery with an upper floor, along the light well behind the church.
    p.append(part(s.box(12.8, 34.0, 29.4, 35.0), 0, 11.0, 3.5, 'gabled'))
    # The south-east wing (the old kitchen), and the stair tower in the court's south corner.
    p.append(part(s.ring([(12.8, 61.6), (34.0, 56.0), (34.0, 67.2), (12.8, 72.6)]), 0, 14.0, 5.0, 'gabled'))
    p.append(part(s.circle(14.3, 62.8, 2.4, 8), 0, 14.0))
    # The wing between the two courts (chapter house and dormitory, with the Nieuw Pand's wing behind it).
    p.append(part(s.box(34.0, 45.5, 20.7, 65.6), 0, 15.0, 5.5, 'gabled'))
    outline = s.ring([
        (0, 0), (38.7, 0), (42.3, -0.3), (46.3, 0.7), (49.5, 3.7), (49.6, 8.0), (47.3, 11.6), (43.0, 13.0),
        (33.9, 12.7), (33.8, 18.8), (32.8, 18.8), (32.9, 21.0), (34.0, 20.7), (45.5, 20.4), (45.5, 65.6),
        (40.9, 65.4), (34.0, 67.2), (0, 75.9), (-0.5, 14.4)])
    mark = [
        '......#....',
        '......#..#.',
        '.....###.#.',
        '.....######',
        '...########',
        '.##########',
        '###########',
        '#.#.#.#.###',
        '#.#.#.#.###',
        '#.#.#.#.###',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 120, 'g': mark}
