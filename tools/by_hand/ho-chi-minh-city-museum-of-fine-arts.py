"""Ho Chi Minh City Museum of Fine Arts, 97A Pho Duc Chinh: the three buildings of the Hui Bon Hoa family's house.

Designed by the French architect Rivera and built from 1929 to 1934 (vietnamdiscovery.com). Building 1, the largest, is a
yellow block of three high floors on a basement, under deep eaves and a red tiled roof; it stands round a narrow court
closed at the back by a lower terrace, and a two-storey porch with twin stairs looks to the street. Building 2 is lower,
with a flat raised middle between two tiled wings. Building 3, at the south corner, has three floors and a hipped roof.

The outlines are OpenStreetMap's; the roofs are read from two drone pictures, the museum's own plan and an Esri satellite
picture. Photographs seen: Building 1 from the front, the corner, above and behind; Buildings 2 and 3 only from a
distance. No height is published: the eaves of Building 1 (19.5 m) are scaled from the front photograph against the mapped
width (37 m); its ridge (24 m) and the heights of Buildings 2 and 3 are estimates.
`along` runs north-west with the street front (328 degrees), `out` north-east, towards Pho Duc Chinh.
"""


def draw(h):
    s = h.site(328, 10.7698, 106.6992)
    part, box = h.part, s.box
    c = 12.2
    # Building 1
    p = [part(box(-6.3, 30.7, 8.1, 20.9), 0, 19.5),
         part(box(-6.3, 5.8, -27.0, 8.1), 0, 19.5),
         part(box(18.0, 30.7, -27.0, 8.1), 0, 19.5),
         part(box(6.8, 17.0, 1.6, 8.1), 0, 19.0),                   # the stair block in the court
         part(box(5.8, 18.0, -27.0, -20.0), 0, 13.6),               # the terrace that closes the court
         part(box(5.8, 8.4, -27.0, -20.0), 13.6, 16.6),
         part(box(15.4, 18.0, -27.0, -20.0), 13.6, 16.6),
         part(box(-7.2, 7.5, -11.5, -1.7), 0, 19.5),                # the bays in the middle of the long sides
         part(box(16.5, 31.3, -11.5, -1.7), 0, 19.5),
         part(box(-7.9, 32.3, 7.0, 22.5), 19.5, 24.0, 4.5, 'hipped'),
         part(box(-7.9, 7.0, -28.6, 22.5), 19.5, 24.0, 4.5, 'hipped'),
         part(box(17.0, 32.3, -28.6, 22.5), 19.5, 24.0, 4.5, 'hipped'),
         part(box(5.8, 18.0, 0.6, 14.0), 19.5, 23.0, 3.5, 'hipped'),
         part(box(-8.2, 8.4, -11.9, -1.3), 19.5, 22.9, 3.4, 'hipped'),
         part(box(15.6, 32.6, -11.9, -1.3), 19.5, 22.9, 3.4, 'hipped')]
    # Its porch: a stair landing, columns, and two tiled balconies.
    p += [part(box(c - 3.6, c + 3.6, 20.9, 25.4), 0, 3.4),
          part(box(c - 6.4, c - 3.6, 22.0, 24.4), 0, 2.4), part(box(c + 3.6, c + 6.4, 22.0, 24.4), 0, 2.4),
          part(box(c - 9.0, c - 6.4, 22.0, 24.4), 0, 1.2), part(box(c + 6.4, c + 9.0, 22.0, 24.4), 0, 1.2),
          part(box(c - 3.2, c - 2.3, 23.4, 24.4), 3.4, 8.8), part(box(c + 2.3, c + 3.2, 23.4, 24.4), 3.4, 8.8),
          part(box(c - 4.4, c + 4.4, 20.9, 25.2), 8.8, 9.5),
          part(box(c - 3.4, c + 3.4, 20.9, 24.4), 9.5, 10.6),
          part(box(c - 3.0, c + 3.0, 20.9, 22.8), 10.6, 12.6),
          part(box(c - 4.6, c + 4.6, 20.9, 24.4), 12.6, 13.3),
          part(box(c - 3.6, c + 3.6, 20.9, 23.4), 13.3, 14.8)]
    # Building 2
    p += [part(box(-53.3, -13.3, 0.7, 18.6), 0, 10.4),
          part(box(-39.1, -27.9, 18.2, 20.3), 0, 10.4),
          part(box(-47.9, -19.5, -9.2, 0.7), 0, 8.0),
          part(box(-43.2, -24.3, -11.5, -9.2), 0, 5.0),
          part(box(-37.2, -25.8, -4.0, 18.4), 8.0, 13.6),
          part(box(-37.6, -25.4, -4.4, 18.8), 13.6, 14.1),
          part(box(-52.6, -38.4, 0.9, 12.8), 10.4, 12.2, 1.8, 'hipped'),
          part(box(-24.8, -14.0, 0.9, 12.8), 10.4, 12.2, 1.8, 'hipped')]
    # Building 3 stands a little askew: its own frame, `out` along its length.
    lon, lat = s.at(-67.6, -8.5)
    t = h.site(317.2, lat, lon)
    p += [part(t.box(-5.6, 5.6, -15.6, 15.4), 0, 12.4),
          part(t.box(-7.0, 7.0, -13.2, 4.6), 0, 13.4),
          part(t.box(-5.6, 5.6, 4.6, 9.4), 12.4, 13.4),
          part(t.box(-5.9, 5.9, 9.4, 15.7), 12.4, 13.0),
          part(t.box(-7.7, 7.7, -16.2, 10.0), 13.4, 17.0, 3.6, 'hipped')]
    mark = ['.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#####.#.',
            '.####.####.',
            '.#.##.##.#.',
            '.####.####.',
            '.#.#####.#.',
            '.#########.']
    outline = [s.box(-6.4, 30.7, -27.0, 20.9),
               s.ring([(-53.4, 18.8), (-53.2, 0.6), (-48.0, 0.7), (-47.9, -9.4), (-43.2, -9.3), (-43.2, -11.6), (-24.3, -11.4),
                       (-24.3, -9.1), (-19.5, -9.1), (-19.6, 0.9), (-13.2, 1.0), (-13.3, 19.2), (-27.9, 18.2), (-27.9, 20.3),
                       (-39.1, 20.2), (-39.1, 18.1)]),
               t.box(-6.4, 6.4, -15.6, 15.4)]
    return {'o': outline, 'p': p, 'v': 238, 'g': mark}
