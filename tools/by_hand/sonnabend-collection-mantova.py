"""Sonnabend Collection Mantova, in the Palazzo della Ragione, Piazza delle Erbe, Mantua (hall built about 1250 as
the commune's palace; the portico on Piazza delle Erbe and the Torre dell'Orologio, Luca Fancelli 1472-73, added under
the Gonzaga; the windows remade about 1700 and the medieval front restored by Aldo Andreani in 1942; the collection
opened in the hall on 29 November 2025).

No other hand-drawn file covers the palace, the Torre dell'Orologio or the Palazzo del Podesta that adjoins it to the
north-east, so this file draws the palace and its clock tower (the tower's door opens into the hall, and its Museo del
Tempo is entered from the hall). The Palazzo del Podesta is left to OpenStreetMap.

Sources: OpenStreetMap way 108444024 (Palazzo della Ragione) and way 93117556 (Torre dell'Orologio), Italian Wikipedia
on both, and photographs on Wikimedia Commons ("Mantova - Palazzo della Ragione.jpg", "20110720 Mantova Palazzo della
Ragione 3575.jpg", "Mantova Palazzo della Ragione 1.jpg"): a long brick hall with crenellated walls and paired
arched windows above a round-arched portico of shops along the piazza, the south-west end a lower gabled front before
the hall's stepped, crenellated gable, and the square tower beside it with a cornice, a smaller belfry stage under a
pediment and pinnacles.

Plan from the mapped outlines (the palace 62.4 by 20.7 m, the tower 10 by 8 m); these are measured from the map, not
published. Estimated from the photographs, scaled by people and the portico: portico 8.5 m deep 6 m, hall walls with
their merlons 18 m and the ridge behind them 22 m, the lower south-west front 12.5 m to the eaves and 16 m to the
ridge, the tower shaft 29 m to the cornice and the belfry with its pediment to 37.5 m. Nothing published gives the
heights.

`along` runs north-east (bearing 46) along the palace from its south corner on the piazza; `out` runs south-east,
towards Piazza delle Erbe, so the portico front is at out = 0 and the back wall at out = -20.7. The tower stands
behind the palace's south-west end, at along -3.3 to 6.8, out -28.8 to -20.6. The pin stands on the hall.
"""

HALL = 18.0       # top of the hall walls with their merlons
RIDGE = 22.0
PORTICO = 8.5


def draw(h):
    s = h.site(46, 45.1581073, 10.7949509)
    part = h.part
    palace = s.ring([(0.0, 0.0), (-0.1, -20.7), (6.8, -20.6), (57.9, -19.3), (62.5, -19.2), (62.5, -16.5),
                     (62.4, -5.7), (62.4, 1.5)])
    tower = s.ring([(6.7, -28.3), (6.8, -20.6), (-0.1, -20.7), (-3.3, -20.8), (-3.3, -28.8)])
    p = []
    # The portico of shops along Piazza delle Erbe, under a lean-to roof.
    p.append(part(s.ring([(0.0, 0.0), (0.0, -6.0), (62.4, -6.0), (62.4, 1.5)]), 0, PORTICO, 1.0, 'skillion'))
    # The hall, crenellated walls with a gabled roof behind them.
    p.append(part(s.ring([(8.0, -6.0), (8.0, -20.6), (57.9, -19.3), (62.5, -19.2), (62.5, -6.0)]), 0, RIDGE,
                  RIDGE - HALL, 'gabled'))
    # The lower gabled front at the south-west end, before the hall's stepped gable.
    p.append(part(s.box(0.0, 8.0, -20.7, -6.0), 0, 16.0, 3.5, 'gabled'))
    # The Torre dell'Orologio: the shaft to its cornice, the cornice, and the belfry under a pediment.
    p.append(part(tower, 0, 29.0))
    p.append(part(s.box(-3.8, 7.3, -29.3, -20.1), 28.2, 29.4))
    p.append(part(s.box(-1.6, 5.1, -27.4, -22.2), 29.4, 37.5, 2.5, 'gabled'))
    # Pinnacles at the belfry's corners.
    for a, o in ((-1.2, -27.0), (4.7, -27.0), (-1.2, -22.6), (4.7, -22.6)):
        p.append(part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 29.4, 37.0, 1.5, 'pyramidal'))
    return {
        'o': [palace, tower],
        'p': p,
        'v': 300,
        'g': [
            '.........#.',
            '........###',
            '........###',
            '#.#.#.#.###',
            '###########',
            '#.##.##.###',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
