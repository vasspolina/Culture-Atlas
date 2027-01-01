"""Musée Léon Dierx, 28 rue de Paris, Saint-Denis (museum since 1912 in the former bishop's house of 1845-46; the
house was rebuilt in the 1960s with its old front copied): a white one-storey block behind a garden, its flat roof
hidden by a balustrade, with a portico of four columns under a balustraded attic in the middle of the street front
and a wide flight of steps; plain flat-roofed museum wings behind, round a yard.

The outline is the land registry's, as OpenStreetMap carries it (way 146919869, named for the museum): the front
block 22.7 by 22.6 m, the portico 8.1 m wide. Heights are from IGN's surface model less terrain (about 1 m rough):
front block 5.5 to 6 m at the roof, drawn 6.5 m with its balustrade; the west wing about 5.2 m; the south wing
3.8 m and 7.1 m. The portico's attic stands about a balustrade's height above the rest in the photographs (image
search: Alamy, filmfrance.net, ile-de-la-reunion.net, all captioned with the museum): drawn 7.8 m, an estimate.
The wings behind were seen only from the air.
`along` runs south-south-east with the street front (162.8 degrees), `out` runs west-south-west, to the back.
"""


def draw(h):
    s = h.site(162.8, -20.883812, 55.449921)
    part, box = h.part, s.box
    p = [
        part(box(-10.5, 12.2, -24, -1.4), 0, 6.5),
        # The portico: floor, attic, steps.
        part(box(-3.5, 4.6, -27.1, -24), 0, 1.4),
        part(box(-3.8, 4.9, -27.4, -24), 5.8, 7.8),
        part(box(-5.5, 6.6, -28.6, -27.1), 0, 1),
        part(box(-5.5, 6.6, -30.1, -28.6), 0, 0.5),
        # The wings behind.
        part(box(-23.7, -10.5, -6.4, 39.5), 0, 5.2),
        part(box(-10.5, 3, 21.4, 30.7), 0, 3.8),
        part(s.ring([(3, 21.4), (20.4, 21.4), (20.4, 38.8), (11.6, 38.8), (11.6, 30.7), (3, 30.7)]), 0, 7.1),
    ]
    for a in (-3.1, -0.8, 1.9, 4.2):
        p.append(part(s.circle(a, -26.7, 0.35, 8), 1.4, 5.8))
    mark = ['...#####...',
            '...#####...',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '..#######..',
            '.#########.']
    o = [s.ring([(-10.5, -1.4), (12.2, -1.4), (12.2, -24), (4.6, -24), (4.6, -27.1), (-3.5, -27.1), (-3.5, -24),
                 (-10.5, -24), (-10.5, -6.4), (-23.7, -6.4), (-23.7, 39.5), (-10.5, 39.5), (-10.5, 30.7), (11.6, 30.7),
                 (11.6, 38.8), (20.4, 38.8), (20.4, 21.4), (-10.5, 21.4)])]
    return {'o': o, 'p': p, 'v': 253, 'g': mark}
