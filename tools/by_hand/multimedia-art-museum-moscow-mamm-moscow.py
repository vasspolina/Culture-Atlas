"""Multimedia Art Museum, Moscow (MAMM, founded 1996 as the Moscow House of Photography), Ostozhenka 16. The museum
holds the whole building: a new block put up behind and in place of the old house on the site, opened after
reconstruction in 2010 (the old building stood gutted in June 2009) and refitted 2022 to 2024 (new roof, foundations
and services). The architect is not named in the sources found.

Sources: OpenStreetMap way 193498236 (name "Мультимедиа Арт Музей", wikidata Q4306979, 4 levels, no height), whose
outline is kept as it is; three photographs on Wikimedia Commons: "Multimedia Art Museum, Moscow (2012) by shakko
01.jpg" and "Multimedia Art Museum, Moscow 2022 May.jpg" (the front on Ostozhenka from the south, with no. 20 on the
left and the turreted corner house no. 14/2 on the right), and "Moscow, Ostozhenka 16 destroyed June 2009 01.JPG"
(the new block with its glass top rising behind no. 14/2). The museum says its shows fill seven floors (some are
below ground).

The building reads as a plain plastered box with a dark glass top floor or two set on it: on Ostozhenka a taller
south section, a slightly lower middle section over the glazed entrance, and above them the glass band, set back a
little, its north end cut off at a slant. No published heights: all are estimated against the neighbours (no. 14/2,
three storeys, cornice about 14 m): the walls 16 m, the south section of the front 18 m, the glass top 23 m. The rear
is not seen in any photograph; the glass top is carried over the whole block, as the 2009 view shows it running the
full length.

`along` runs north-east along the Ostozhenka front (bearing 37) from the building's south front corner; `out` runs
south-east, towards the street, so the building lies at out 0 to -55. The pin stands on the building, about 8 m from
the middle of its outline.
"""

WALL = 16.0      # the box: the middle section of the front and the side walls
SOUTH = 18.0     # the taller south section of the Ostozhenka front
GLASS = 23.0     # the top of the dark glass band


def draw(h):
    s = h.site(37, 55.741401, 37.5986246)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (-0.0, -15.4), (-2.4, -44.6), (19.6, -47.4), (18.9, -53.6), (32.2, -54.9), (32.6, -51.6),
        (39.2, 0.0), (35.8, 2.2), (10.8, 0.7)])
    p = []
    # The box on the whole outline.
    p.append(part(outline, 0, WALL))
    # The taller south section of the front, to the left of the entrance.
    p.append(part(s.box(0.0, 17.0, -12.0, 0.4), WALL, SOUTH))
    # The glass top, set back from the front, its street corner at the north end cut off.
    p.append(part(s.ring([
        (0.0, -3.0), (35.5, -3.0), (38.4, -6.5), (33.4, -46.0), (19.6, -47.4), (-2.4, -44.6), (0.0, -15.4)]),
        WALL, GLASS))
    # The slant at the cut corner, in two steps down to the wall.
    p.append(part(s.ring([(35.5, -3.0), (36.8, -1.9), (38.9, -2.5), (38.4, -6.5)]), WALL, 20.5))
    p.append(part(s.ring([(36.8, -1.9), (37.6, -1.2), (39.1, -1.0), (38.9, -2.5)]), WALL, 18.0))
    return {
        'o': [outline],
        'p': p,
        'v': 307,
        'g': [
            '...........',
            '.##########',
            '.#.#.#.#.##',
            '###########',
            '###.......#',
            '###.......#',
            '###########',
            '###.......#',
            '###.......#',
            '###.#####.#',
            '###########',
        ],
    }
