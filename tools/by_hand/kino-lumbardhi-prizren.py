"""Kino Lumbardhi, Prizren: the long plain cinema on the river, one hipped tile roof along the street and a slightly taller
end block to the east, with the open-air yard behind.

Sources: the Esri aerial of August 2019 for the roof (36 x 16 m, turned 4 degrees from the OpenStreetMap outline, which is
also 6 m too short), and photographs of the river front and of the yard side before the restoration that began in 2025. No
open height survey was found for Kosovo, so the heights were solved from the river photograph and the yard photograph
together on the aerial plan: eaves 7.2 m, ridge 11.8 m, end block eaves 7.6 to 8 m and top 12.4 m, right to about 0.8 m.
They count from the street along the river.
Estimated: the depth and height of the lean-to in the yard (3 x 7 m, 4 m high), which the aerial shows only in shade, and
the level of the yard, drawn as the street although the photographs put it perhaps a metre higher.
The open-air screen, the small house in the yard, the kiosk, chimneys and windows are left out.

`along` runs along the river front towards the east (bearing 97.1), `out` from the yard to the river in the south.
"""


def draw(h):
    s = h.site(97.1, 42.2098879, 20.7399595)
    p = []
    # the hall under its long hipped roof
    p.append(h.part(s.box(-18.1, 7.9, -6.8, 7.8), 0, 7.2))
    p.append(h.part(s.box(-18.6, 16.9, -7.4, 8.3), 7.2, 11.8, 4.6, 'hipped'))
    # the end block with the foyer and offices
    p.append(h.part(s.box(7.9, 16.9, -6.8, 7.8), 0, 7.7))
    p.append(h.part(s.box(7.5, 17.4, -7.3, 8.3), 7.7, 12.4, 4.7, 'pyramidal'))
    # the lean-to in the yard
    q = h.part(s.box(-9.5, -2.5, -9.8, -6.8), 0, 4.4, .9, 'skillion')
    q[5] = 7.1
    p.append(q)

    return {
        'o': [s.ring([(-18.1, -6.8), (-9.5, -6.8), (-9.5, -9.8), (-2.5, -9.8), (-2.5, -6.8), (16.9, -6.8), (16.9, 7.8),
                      (-18.1, 7.8)])],
        'p': p,
        'v': 335,
        'g': ['........#..',
              '..#######..',
              '.#########.',
              '###########',
              '###########',
              '###########',
              '##.##.##.##',
              '##.##.##.##'],
    }
