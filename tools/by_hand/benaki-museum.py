"""Benaki Museum, Athens (the Benakis family house at Koumbari 1 and Vasilissis Sofias; built 1867-68 for Ioannis
Peroglou, remodelled by Anastasios Metaxas for Emmanouil Benakis in 1910, west wing for the museum 1929-31, later
extensions by Alekos and Stefanos Kalligas completed 1997).

OpenStreetMap outlines the house well (way 23183030, three levels, no height): a 34 by 24 m rectangle on the corner,
its south front on Vasilissis Sofias set back behind a walled garden, a notch in that front between the main block and
the 1929-31 west wing. Behind it, sharing its north wall, a mapped block runs back along the west side of the plot
(way 220947029); its wide southern piece, 21 by 9 m, is taken here as the museum's rear extension (the late-1990s new
wing was built on the open space at the back of the site), seen in the photographs as a plain white volume rising
behind the west wing. The narrow strip the same way runs on north to the Plateia Filikis Etaireias is left out: nothing
seen shows that it belongs to the museum or how high it stands.
Sources: photographs on Wikimedia Commons (the south front from Vasilissis Sofias, and three views from the south-east
corner showing the Koumbari side), Esri aerial imagery, Greek Wikipedia and the museum's timeline for the dates.
No heights are published; all are estimates from the photographs against the porch columns and people: main block to
the top of its balustrade 13.5 m (cornice 12 m), west wing 12 m, the terrace in the notch 10.5 m, the small balustraded
pavilion on the main block's roof 16.5 m, the rear extension 14.5 m. The Doric porch under the first-floor balcony in
the middle of the south front is from the photographs, about 7 m wide and 2.5 m deep.

`along` runs east-south-east with the Vasilissis Sofias front, from the west wing (along = -16.7) to the corner with
Koumbari (17.5); `out` runs south-south-west, towards the avenue: the front is at out = 13.6, the back at -10.5.
"""


def draw(h):
    s = h.site(97.7, 37.97603, 23.74034)
    part = h.part
    house = s.ring([(17.5, 13.6), (-1.1, 13.6), (-1.1, 9.0), (-7.6, 9.0), (-7.6, 13.0), (-16.7, 13.0),
                    (-16.7, -10.5), (17.5, -10.5)])
    rear = s.box(-18.6, 2.4, -19.2, -10.5)
    p = []
    # The rear extension behind the house, across its west half.
    p.append(part(rear, 0, 14.5))
    # The house as a whole to the terrace level of the notch and the rear parts.
    p.append(part(house, 0, 10.5))
    # The main block on the corner: three bays to the avenue, seven along Koumbari; cornice, then the balustrade.
    p.append(part(s.box(-1.1, 17.5, -10.5, 13.6), 10.5, 12.0))
    p.append(part(s.box(-1.1, 17.5, -10.5, 13.6), 12.0, 13.5))
    # The 1929-31 west wing, a little lower, with its own balustrade.
    p.append(part(s.box(-16.7, -7.6, -2.0, 13.0), 10.5, 12.0))
    # The small balustraded pavilion on the main block's roof, set back from the front, towards the corner.
    p.append(part(s.box(6.5, 15.0, 3.5, 11.0), 13.5, 16.5))
    # The Doric porch: four columns carrying the first-floor balcony in the middle of the south front.
    for a in (4.9, 7.1, 9.3, 11.5):
        p.append(part(s.circle(a, 15.6, 0.35, 12), 0, 5.4))
    p.append(part(s.box(4.4, 12.0, 13.6, 16.1), 5.4, 6.2))
    outline = [house, rear]
    # Its mark: the south front of the main block, the roof pavilion, balustrade, pedimented windows and the porch.
    mark = ['....###....',
            '....#.#....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # From the corner of Vasilissis Sofias and Koumbari, looking north-west at the porch front and the Koumbari side.
    return {'o': outline, 'p': p, 'v': 330, 'g': mark}
