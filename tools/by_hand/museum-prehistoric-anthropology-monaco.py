"""Museum of Prehistoric Anthropology of Monaco, 56 bis boulevard du Jardin Exotique (the museum's own building beside
the Jardin Exotique, in use since about 1960).

Two windowless stone-faced halls, each about 10 by 20 m, stand end to end on a low ground storey; their fronts hang over
a walk on thin columns that runs the length of the east side, and between them a lower glazed middle holds the door
under the museum's name. A tiled forecourt lies before it. From photographs of the front and of both ends with the
lettering MUSEE D'ANTHROPOLOGIE PREHISTORIQUE (map-monaco.com, the museum's own site; provencelovers.fr; hominides.com),
OpenStreetMap's building parts (ways 690021774, 690021776, 690021777 and 690021767) and Esri World Imagery, which shows
the two roofs with their rooflights. Heights are read from the photographs against the columned walk, taken as 3.2 m:
halls about 12.7 m (the blank box is three times the walk in the front view), the middle about 11 m. The forecourt, which OpenStreetMap maps as part of the building, is left out.
The frame is east (`along`) and south (`out`), its middle the record's pin.
"""


def draw(h):
    s = h.site(90, 43.7320036, 7.413935)
    G, T = 3.2, 12.7
    north = [(-8.8, -29.3), (0.9, -30.9), (4.1, -11.0), (-5.7, -10.1)]
    south = [(-4.4, -2.1), (5.1, -3.7), (8.6, 16.4), (-0.9, 18.0)]
    north_in = [(-8.8, -29.3), (-2.8, -30.3), (0.6, -10.5), (-5.7, -10.1)]
    south_in = [(-4.4, -2.1), (1.6, -3.2), (5.3, 16.9), (-0.9, 18.0)]
    middle = [(-5.7, -10.1), (0.6, -10.5), (1.6, -3.2), (-4.4, -2.1), (-6.4, -1.7), (-7.8, -9.8)]
    p = [h.part(s.ring(north_in), 0, G), h.part(s.ring(south_in), 0, G),
         h.part(s.ring(north), G, T), h.part(s.ring(south), G, T),
         h.part(s.ring(middle), 0, 11.2),
         # the flat hood over the door
         h.part(s.ring([(0.6, -10.5), (3.7, -10.9), (4.7, -3.6), (1.6, -3.2)]), 3.0, 3.5),
         # the low room at the north end
         h.part(s.ring([(-3.7, -30.2), (-4.6, -37.2), (-0.1, -37.7), (0.9, -30.9)]), 0, G)]

    # the columns of the walk, under the front edge of each hall
    def columns(a, b, n):
        for k in range(n):
            t = (k + 0.5) / n
            x, y = a[0] + (b[0] - a[0]) * t - 0.35, a[1] + (b[1] - a[1]) * t
            p.append(h.part(s.box(x - 0.2, x + 0.2, y - 0.2, y + 0.2), 0, G))
    columns((0.9, -30.9), (4.1, -11.0), 6)
    columns((5.1, -3.7), (8.6, 16.4), 6)
    mark = ['###.....###',
            '###.....###',
            '###.###.###',
            '###.###.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = [s.ring([(-8.8, -29.3), (-3.7, -30.2), (-4.6, -37.2), (-0.1, -37.7), (0.9, -30.9), (4.1, -11.0), (3.7, -10.9), (4.7, -3.6),
                 (5.1, -3.7), (8.6, 16.4), (-0.9, 18.0), (-4.4, -2.1), (-6.4, -1.7), (-7.8, -9.8), (-5.7, -10.1)])]
    return {'o': o, 'p': p, 'v': 261, 'g': mark}
