"""Museo Picasso Malaga: the Palacio de los Condes de Buenavista on the Calle San Agustin (built from about 1530 for
Diego de Cazalla, on Nasrid remains; a two-storey Renaissance palace of ashlar round a galleried courtyard, with a
corner tower, the torre mirador, at its south-west corner), turned into the museum by Richard Gluckman (Gluckman
Mayner) with Isabel Camara and Rafael Martin Delgado, opened 27 October 2003, with new white cubic buildings behind it
on houses the museum bought: a long gallery wing under a glass roof, and a second block across the Calle Postigo de
San Agustin with the auditorium, library and offices.

OpenStreetMap maps the museum as two outlines (relation 12123064: ways 532504471 and 891202070), the palace as
relation 12121786 (outer 257056692, courtyard 532504484), and the cadastre's building parts with storeys; the atlas's
own file stood it as flat blocks of 3.2 to 9.6 m. Here the palace outline, its courtyard and the second block are
OpenStreetMap's; the ranges, tower and gallery are laid out from those outlines and from an aerial photograph (Esri
World Imagery: tiled pitched roofs round the courtyard, the gallery wing's long glass roof, the garden with trees
south-west of the palace, the white flat roofs of the second block). Photographs seen (Wikimedia Commons): the tower
from the south-west with the whitewashed garden wing beside it (Palacio de Buenavista2.jpg), the tower at the end of
the Calle San Agustin from the north (Malaga-Palacio de los Condes de Buenavista-2011092110534.jpg), and the tower
from a side street (Malaga Picasso-Museum2004.jpg): a plain square stone tower of four stages, an open two-arched
loggia at the top under a low hipped tiled roof.

No heights are published. Estimated from the photographs: the tower about 2.9 times as tall as its 6.3 m face, 20 m
to the eaves and 22.5 m to the roof's peak; the palace ranges 12.5 m to the eaves (the garden wing's eaves stand at
about two thirds of the tower's) under tiled roofs about 3 m high. The gallery wing (three storeys in the cadastre)
12.5 m with its glass roof raised 1 m; the parts the cadastre gives one storey 4 m; the second block two storeys
(7.5 m, the cadastre) with its middle cube, the auditorium's white roof, at an estimated 10.5 m. The garden is open
ground and is not drawn.

`along` runs north-north-east up the Calle San Agustin (bearing 30) from the tower's south-west face (along = 0) to
the palace's north end (along = 33); `out` runs east-south-east into the block, from the tower's street face
(out = 0) and the palace front (out = 6.3) to the gallery wing (out 36 to 55) and the second block (out 56 to 104).
The origin is the tower's street corner.
"""

O_LAT, O_LON = 36.721602, -4.418603

# OpenStreetMap: the palace (way 257056692), its courtyard (way 532504484) and the museum's second block
# (way 891202070), as along/out in the frame below.
PALACE = [(8.8, 6.3), (14.7, 6.3), (28.0, 6.1), (28.2, 9.5), (32.1, 9.1), (32.7, 18.0), (32.8, 19.2), (33.0, 21.6),
          (28.7, 21.8), (28.9, 32.4), (31.4, 32.5), (36.8, 32.8), (36.7, 37.9), (36.4, 45.7), (36.5, 47.1),
          (32.4, 47.4), (29.4, 47.6), (29.6, 49.1), (26.9, 49.2), (24.8, 49.6), (19.9, 50.7), (15.9, 51.5),
          (0.7, 54.2), (-4.4, 55.1), (-5.8, 55.5), (-7.2, 49.9), (-5.8, 49.6), (-7.1, 43.8), (-2.0, 42.7),
          (-2.9, 38.9), (-5.4, 39.0), (-5.2, 31.3), (-0.8, 31.4), (-0.8, 30.0), (-0.6, 23.3), (-0.2, 8.2),
          (-0.1, 5.1), (-0.1, 0.0), (8.8, 0.0)]
COURT = [(17.9, 24.9), (18.1, 15.3), (9.1, 15.2), (8.9, 24.7)]
SECOND = [(21.2, 90.5), (21.5, 90.9), (22.9, 94.5), (30.7, 91.3), (29.8, 89.8), (21.2, 74.2), (17.6, 69.5),
          (16.4, 68.2), (12.2, 68.7), (4.0, 69.7), (1.1, 56.6), (-3.3, 57.3), (-8.4, 58.1), (-9.4, 60.6),
          (-11.8, 61.4), (-10.7, 66.5), (-9.1, 73.3), (-6.9, 82.9), (-4.5, 83.2), (2.4, 83.8), (3.0, 83.8),
          (2.9, 85.4), (-6.4, 85.2), (-5.0, 91.5), (-6.4, 91.8), (-5.3, 97.1), (-3.8, 104.0), (4.0, 102.3),
          (4.3, 103.6), (14.3, 101.9), (14.9, 96.0), (14.6, 91.5), (16.4, 91.3)]
# The gallery wing (cadastre part, way 891077590) and its glass roof (from the aerial photograph).
GALLERY = [(-5.8, 49.6), (-7.1, 43.8), (-2.0, 42.7), (11.0, 40.2), (31.5, 36.3), (34.1, 35.8), (36.5, 47.1),
           (32.4, 47.4), (29.4, 47.6), (29.6, 49.1), (26.9, 49.2), (24.8, 49.6), (19.9, 50.7), (15.9, 51.5),
           (0.7, 54.2), (-4.4, 55.1)]
GLASS = [(31.0, 37.6), (33.4, 45.6), (-3.2, 52.6), (-5.4, 45.0)]

EAVES, ROOF = 12.5, 3.0


def draw(h):
    s = h.site(30, O_LAT, O_LON)
    part = h.part
    p = []

    # The torre mirador at the street corner: 20 m to the eaves, low hipped tiled roof.
    p.append(part(s.box(-0.1, 8.8, 0.0, 6.3), 0, 22.5, 2.5, 'hipped'))
    # The street range on the Calle San Agustin, from the tower to the north end.
    p.append(part(s.box(-0.1, 28.0, 6.3, 15.2), 0, EAVES + ROOF, ROOF, 'gabled'))
    # The north end and the north range beside the courtyard.
    p.append(part(s.box(28.0, 32.8, 6.1, 21.7), 0, EAVES + ROOF, ROOF, 'gabled'))
    p.append(part(s.box(18.0, 28.8, 15.2, 32.4), 0, EAVES + ROOF, ROOF, 'hipped'))
    # The south range over the garden (the whitewashed wing beside the tower).
    p.append(part(s.box(-0.6, 9.0, 15.2, 31.3), 0, EAVES + ROOF, ROOF, 'hipped'))
    # The range closing the courtyard on the east.
    p.append(part(s.box(9.0, 18.0, 24.9, 32.4), 0, EAVES + ROOF, ROOF, 'gabled'))
    # The back ranges between the palace and the gallery, lower, with flat terraces.
    p.append(part(s.ring([(-5.2, 31.3), (31.4, 32.5), (31.5, 36.3), (-2.0, 42.7), (-2.9, 38.9), (-5.4, 39.0)]), 0, 11.0))
    # The gallery wing and its long glass roof.
    p.append(part(s.ring(GALLERY), 0, 12.5))
    p.append(part(s.ring(GLASS), 12.5, 13.5))
    # One-storey pieces at the gallery's ends.
    p.append(part(s.ring([(-4.4, 55.1), (-5.8, 55.5), (-7.2, 49.9), (-5.8, 49.6)]), 0, 4.0))
    p.append(part(s.ring([(31.5, 36.3), (31.4, 32.5), (36.8, 32.8), (36.7, 37.9), (36.4, 45.7), (36.5, 47.1), (34.1, 35.8)]), 0, 4.0))
    # The second block: two storeys of white cubes, and the auditorium's taller cube in the middle.
    p.append(part(s.ring(SECOND), 0, 7.5))
    p.append(part(s.ring([(8.6, 65.6), (12.6, 77.6), (-3.0, 82.2), (-6.4, 70.0)]), 7.5, 10.5))

    return {
        'o': [s.ring(PALACE), s.ring(COURT), s.ring(SECOND)],
        'p': p,
        'v': 70,
        'g': [
            '..#........',
            '.###.......',
            '#####......',
            '#.#.#......',
            '#####......',
            '#####......',
            '###########',
            '#####.....#',
            '#####.....#',
            '#####.....#',
            '###########',
        ],
    }
