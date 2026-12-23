"""SECCA (Southeastern Center for Contemporary Art, since 2023 NCMA Winston-Salem), 750 Marguerite Drive,
Winston-Salem: the house James G. Hanes built in 1929 (English Tudor/Norman revival, brick and half-timber under steep
brown roofs), left to the gallery on his death in 1972, with the flat-roofed gallery building added on its south-east
side for the move in 1977 and enlarged in 1990. The campus has been closed since 2026 for a renovation and expansion
(Stitch Design Shop; construction from autumn 2026); nothing of the expansion is drawn.

Sources: the OpenStreetMap outline of the gallery building (way 31295942, named NCMA Winston-Salem (formerly SECCA),
from Bing), which matches the white roof on Esri World Imagery to about 2 m; the house is not mapped and is traced
from the same imagery (zoom 20, shifted 2 m east to agree with the mapped outline). Wikipedia for the dates. No
ground-level photograph could be found, so every height is an estimate from the aerial view and its shadows (cast to
the north-east): the house's main range about 7.5 m to the eaves under a roof of about 5.5 m, its wings a little
lower; the gallery steps down from a south-western band of about 12 m to a central roof of about 10.5 m and an 8 m
entrance block by the house, with a triangular south-eastern end at about 11 m and round stair towers at the north-west
and south corners. Published: dates only.

`along` runs south-east (bearing 126) down the length of the gallery; `out` runs south-west. The origin is the pin,
which stands on the gallery's roof; the house lies at along -77 to -30, at its north-west end.
"""


def draw(h):
    s = h.site(126)
    part = h.part
    gallery = [
        (35.9, -31.0), (54.3, 3.6), (14.8, 3.5), (7.3, 13.3), (-35.4, 11.5), (-36.0, 12.8), (-37.3, 14.0),
        (-39.1, 14.2), (-40.3, 13.6), (-44.2, 19.7), (-46.7, 18.6), (-43.4, 14.0), (-54.3, 13.3), (-50.5, 7.5),
        (-51.9, 6.7), (-51.3, 5.9), (-52.1, 5.2), (-45.5, -4.1), (-44.7, -3.2), (-36.1, -15.7), (-34.8, -13.9),
        (-31.7, -19.2), (-22.2, -23.8), (-17.3, -14.8), (23.1, -11.8)]
    house = [
        [(-76.8, 24.6), (-56.7, -7.2), (-46.5, -1.8), (-66.3, 31.0)],
        [(-51.2, -14.1), (-35.7, -30.6), (-30.2, -24.1), (-45.7, -8.4)],
        [(-63.7, 18.1), (-53.2, 8.9), (-42.4, 22.7), (-52.9, 31.9)]]
    p = []
    # --- the Hanes house (1929) ---
    # Main range, running east-north-east, gabled.
    p.append(part(s.ring(house[0]), 0, 13.0, 5.5, 'gabled'))
    # Eastern (service) wing with its dormers, a little lower.
    p.append(part(s.ring(house[1]), 0, 11.5, 5.0, 'gabled'))
    # Southern cross wing towards the terrace.
    p.append(part(s.ring(house[2]), 0, 11.0, 5.0, 'gabled'))
    # Chimneys.
    p.append(part(s.box(-60.0, -58.6, 4.0, 5.4), 7.0, 15.5))
    p.append(part(s.box(-71.0, -69.6, 21.0, 22.4), 7.0, 15.5))
    p.append(part(s.box(-42.0, -40.6, -20.0, -18.6), 6.0, 14.0))
    # --- the gallery building (1977, enlarged 1990) ---
    # Entrance block against the house.
    p.append(part(s.ring([(-54.3, 13.3), (-45.5, -4.1), (-36.1, -15.7), (-31.7, -19.2), (-22.2, -23.8),
                          (-17.3, -14.8), (-30.0, -3.0), (-40.0, 12.0)]), 0, 8.0))
    # The south-western band, the tallest roof.
    p.append(part(s.ring([(-36.0, -3.0), (14.0, -2.0), (14.8, 3.5), (7.3, 13.3), (-35.4, 11.5)]), 0, 12.0))
    # The central roof, stepping down to the north-east.
    p.append(part(s.ring([(-30.0, -3.0), (-17.3, -14.8), (21.0, -11.9), (15.0, -2.0)]), 0, 10.5))
    # The triangular south-eastern end.
    p.append(part(s.ring([(23.1, -11.8), (35.9, -31.0), (54.3, 3.6), (14.8, 3.5), (14.0, -2.0)]), 0, 11.0))
    # Round stair towers at the north-west and south corners, and the small round stair by the house.
    p.append(part(s.circle(-41.0, 8.3, 3.4, 20), 0, 12.5))
    p.append(part(s.circle(53.1, 3.3, 3.6, 20), 0, 11.5))
    p.append(part(s.circle(-38.0, 13.0, 1.8, 16), 0, 6.0))
    # Half-round bays on the south-west wall.
    p.append(part(s.circle(-25.4, 13.0, 1.8, 16), 0, 9.0))
    p.append(part(s.circle(22.5, 4.6, 1.8, 16), 0, 9.0))
    return {
        'o': [s.ring(gallery)] + [s.ring(r) for r in house],
        'p': p,
        'v': 200,
        'g': [
            '...........',
            '...........',
            '.#...#.....',
            '###.###....',
            '#####.#....',
            '#######....',
            '###########',
            '#######.#.#',
            '###########',
            '###########',
            '...........',
        ],
    }
