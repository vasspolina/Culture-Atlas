"""Opernhaus Zurich, Sechselaeutenplatz (Fellner & Helmer, 1890-91; extension on the Utoquai side by Claude Paillard
and partners, 1984).

OpenStreetMap maps the house in good detail (way 31966519 and its building:parts 1577985066-79, heights that read as
survey heights): the main block to 16.5 m with its lower side strips (12.9 m), the front attic (17.9 m), the
octagonal pyramid roof over the auditorium (to 22.3 m) and its lantern (25.5 m), the fly tower (24.1 m, mansard to
32.9 m), and the porch and door booths at the front. Those rings are copied here in metres, since
assets/buildings/opernhaus-zurich.json is overwritten by this file's output. Kept as mapped. Added from photographs
(Wikimedia Commons: the front from the Sechselaeutenplatz, "Opernhaus Zuerich-hoch-msu-3031"; the south-west side from
the Utoquai and from the terrace, 2011) and Esri aerial imagery (the octagonal roof, the fly tower, the porch): the two
pediment pavilions that flank the column front, and the statue groups on them and on the corners of the front block.
The 1984 extension (way 31966596, same address, Sechselaeutenplatz 1; houses the Bernhard-Theater and opera rooms) is
kept as mapped too, with its parts 1577985060-65 (3.5 to 11.5 m).
Published: 1891 (opening), Fellner & Helmer; every height is OpenStreetMap's. Estimated from the front photograph,
scaled on the 16.5 m cornice: the pavilions to 19 m with pediments to 20.3 m, statue groups to about 23 m on the
pavilions and 21 m on the corners, the porch with its balcony to 9.5 m (mapped 7.5 m; the photograph shows it at more
than half the cornice height).

Frame: origin at the record's pin (on the auditorium); `along` runs 153.9 degrees, from the front (on the
Sechselaeutenplatz, to the north-north-west) through the auditorium to the stage and fly tower; `out` runs to its
right, south-west, towards the Utoquai and the lake, where the extension stands (out 17 to 66). The front faces the
square, so the camera looks along the house, south-south-east.
"""

OUTLINE = [(-24.6, 17.5), (-18.4, 17.5), (-18.2, 16.9), (-5.9, 17.2), (-5.9, 16.8), (1.5, 16.9), (1.5, 17.9),
           (6.1, 18.0), (6.0, 17.6), (22.4, 17.7), (22.4, 18.0), (27.1, 18.1), (27.0, 17.8), (33.1, 17.8), (33.0, 7.5),
           (33.7, 7.5), (33.7, -7.1), (33.1, -7.1), (33.1, -17.4), (27.1, -17.4), (27.0, -17.7), (22.3, -17.7),
           (22.4, -17.3), (6.2, -17.4), (6.2, -17.7), (1.4, -17.8), (1.5, -16.7), (-5.7, -16.7), (-5.8, -17.1),
           (-18.1, -16.7), (-18.1, -17.4), (-24.6, -17.4), (-24.6, -10.6), (-28.8, -10.6), (-28.7, -9.4), (-33.3, -9.4),
           (-33.3, -4.1), (-34.2, -4.1), (-34.2, -2.3), (-33.3, -2.3), (-33.4, -0.8), (-34.2, -0.8), (-34.2, 1.0),
           (-33.3, 1.0), (-33.3, 2.5), (-34.2, 2.5), (-34.2, 4.2), (-33.4, 4.2), (-33.3, 9.5), (-28.7, 9.6),
           (-28.8, 10.8), (-24.6, 10.8)]

# The opera house as mapped: (ring, base, top, roof height, roof shape).
HOUSE = [
    # main block to the cornice, without the two low side strips
    ([(-24.7, -15.1), (-24.6, -17.4), (-18.1, -17.4), (-18.1, -16.7), (-17.6, -16.8), (-17.9, -13.3), (0.9, -13.3),
      (1.0, -16.7), (1.5, -16.7), (1.4, -17.8), (6.2, -17.7), (6.2, -17.4), (22.4, -17.3), (22.3, -17.7),
      (27.0, -17.7), (27.1, -17.4), (33.1, -17.4), (33.1, -7.1), (33.7, -7.1), (33.7, 7.5), (33.0, 7.5), (33.1, 17.8),
      (27.0, 17.8), (27.1, 18.1), (22.4, 18.0), (22.4, 17.7), (6.0, 17.6), (6.1, 18.0), (1.5, 17.9), (1.5, 16.9),
      (0.8, 16.8), (0.8, 13.6), (-18.2, 13.6), (-17.8, 16.9), (-18.2, 16.9), (-18.4, 17.5), (-24.6, 17.5),
      (-24.6, 10.8), (-28.8, 10.8), (-28.7, 9.6), (-29.2, 9.5), (-29.2, -9.4), (-28.7, -9.4), (-28.8, -10.6),
      (-24.6, -10.6)], 0, 16.5, 0, ''),
    # the low side strips along the auditorium
    ([(-10.9, -17.1), (1.0, -16.7), (0.9, -13.3), (-17.9, -13.3), (-17.6, -16.8), (-10.9, -16.7)], 0, 12.9, 0, ''),
    ([(0.8, 16.8), (-5.9, 16.8), (-5.9, 17.2), (-17.8, 16.9), (-18.2, 13.6), (0.8, 13.6)], 0, 12.9, 0, ''),
    # the attic of the front block
    ([(-28.8, -10.6), (-24.6, -10.6), (-24.6, -17.4), (-18.1, -17.4), (-18.2, -11.9), (-19.1, -11.9), (-19.0, -14.3),
      (-23.9, -14.3), (-23.5, -7.0), (-19.7, -7.1), (-17.1, -4.8), (-17.1, 5.1), (-19.9, 7.3), (-23.5, 7.3),
      (-23.9, 14.6), (-19.0, 14.7), (-19.0, 12.2), (-18.3, 12.2), (-18.4, 17.5), (-24.6, 17.5), (-24.6, 10.8),
      (-28.8, 10.8), (-28.4, 5.9)], 16.5, 17.9, 0, ''),
    # the octagonal roof over the auditorium and its lantern
    ([(5.7, -12.6), (8.0, -8.7), (7.8, 9.3), (6.1, 13.0), (-11.5, 13.0), (-17.0, 5.4), (-17.1, -5.2), (-11.4, -12.6)],
     16.5, 22.3, 5.3, 'pyramidal'),
    ([(-1.8, -1.5), (-1.0, -0.6), (-0.9, 1.1), (-1.9, 1.8), (-3.8, 1.9), (-4.7, 0.9), (-4.6, -0.7), (-3.7, -1.5)],
     22.3, 25.5, 1.1, 'pyramidal'),
    # the fly tower and its mansard
    ([(25.7, -9.9), (25.6, 10.3), (25.9, 10.3), (25.9, 12.9), (23.6, 12.8), (23.6, 12.2), (9.8, 12.1), (9.8, 12.8),
      (7.5, 12.7), (8.0, -9.9), (7.5, -10.0), (7.5, -12.3), (9.8, -12.3), (9.8, -11.9), (23.7, -11.8), (23.7, -12.2),
      (25.9, -12.2), (26.0, -10.0)], 16.5, 24.1, 0, ''),
    ([(8.8, 11.4), (8.7, -11.0), (24.6, -11.0), (24.7, 11.4)], 24.1, 32.9, 6.3, 'mansard'),
    # the porch (raised from the mapped 7.5 m, see above), the landings beside it and the three glass door booths
    ([(-33.7, 2.5), (-33.3, 2.5), (-33.7, -0.8), (-33.4, -0.8), (-33.7, -4.1), (-33.3, -4.1), (-33.4, -6.0),
      (-29.2, -5.9), (-29.2, 6.1), (-33.4, 6.2)], 0, 9.5, 0, ''),
    ([(-33.3, -9.4), (-29.2, -9.4), (-29.2, -5.9), (-33.4, -6.0)], 0, 2.2, 0, ''),
    ([(-33.4, 6.2), (-29.2, 6.1), (-29.2, 9.5), (-33.3, 9.5)], 0, 2.2, 0, ''),
    ([(-33.7, -4.1), (-33.7, -2.3), (-34.2, -2.3), (-34.2, -4.1)], 0, 2.2, 0, ''),
    ([(-33.7, -0.8), (-33.7, 1.0), (-34.2, 1.0), (-34.2, -0.8)], 0, 2.2, 0, ''),
    ([(-33.7, 2.5), (-33.7, 4.2), (-34.2, 4.2), (-34.2, 2.5)], 0, 2.2, 0, ''),
]

# The 1984 extension on the Utoquai side, as mapped.
EXTENSION_OUTLINE = [(34.8, 65.5), (35.2, 65.6), (35.2, 43.1), (16.2, 43.1), (16.2, 38.5), (28.2, 38.5), (28.2, 31.6),
                     (27.2, 31.6), (27.2, 18.3), (26.8, 18.0), (1.5, 17.9), (1.5, 16.8), (-18.2, 16.9), (-18.4, 17.5),
                     (-24.3, 17.5), (-24.3, 21.4), (-34.4, 21.0), (-34.4, 25.6), (-32.4, 25.6), (-32.4, 35.0),
                     (-34.5, 35.0), (-34.8, 38.4), (-30.8, 38.4), (-31.2, 59.7), (-30.8, 60.5)]
EXTENSION = [
    ([(35.2, 65.6), (-30.8, 60.5), (-31.2, 59.7), (-31.2, 42.9), (35.2, 43.1)], 0, 10.6, 0, ''),
    ([(-16.8, 49.7), (9.1, 49.8), (9.1, 58.7), (-16.7, 56.8)], 10.6, 11.5, 0, ''),
    ([(3.7, 43.0), (3.7, 23.1), (8.0, 23.1), (8.0, 30.0), (20.1, 30.1), (20.1, 33.5), (16.2, 33.5), (16.2, 43.1)],
     0, 9.2, 0, ''),
    ([(1.2, 20.3), (5.5, 20.3), (5.5, 18.4), (0.8, 18.4), (0.8, 16.8), (1.5, 16.8), (1.5, 17.9), (26.8, 18.0),
      (27.2, 18.3), (27.2, 33.5), (20.1, 33.5), (20.1, 30.1), (8.0, 30.0), (8.0, 23.1), (3.7, 23.1), (3.7, 36.5),
      (1.2, 36.5)], 0, 7.5, 0, ''),
    ([(27.2, 33.5), (27.2, 31.6), (28.2, 31.6), (28.2, 38.5), (16.2, 38.5), (16.2, 33.5)], 0, 3.5, 0, ''),
    ([(-30.8, 41.3), (-30.8, 38.4), (-34.8, 38.4), (-34.5, 35.0), (-32.4, 35.0), (-32.4, 25.6), (-34.4, 25.6),
      (-34.4, 21.0), (-24.3, 21.4), (-24.3, 17.5), (-18.4, 17.5), (-18.2, 16.9), (0.8, 16.8), (0.8, 18.4), (5.5, 18.4),
      (5.5, 20.3), (1.2, 20.3), (1.2, 36.5), (3.7, 36.5), (3.7, 43.0), (1.5, 43.0), (-0.9, 40.5), (-3.4, 43.0),
      (-30.8, 42.9)], 0, 3.5, 0, ''),
]


def draw(h):
    s = h.site(153.9, 47.36497, 8.54683)
    part = h.part
    p = [part(s.ring(r), b, t, roof, shape) for r, b, t, roof, shape in HOUSE + EXTENSION]

    # The two pediment pavilions flanking the column front, their gables to the square.
    for o0, o1 in ((-10.6, -5.5), (5.5, 10.6)):
        p.append(part(s.box(-28.8, -22.5, o0, o1), 16.5, 20.3, 1.3, 'gabled'))
        # the statue group on a pedestal behind the pediment
        p.append(part(s.box(-24.4, -22.6, (o0 + o1) / 2 - 1.0, (o0 + o1) / 2 + 1.0), 20.3, 21.2))
        p.append(part(s.circle(-23.5, (o0 + o1) / 2, 0.9, 12), 21.2, 23.2, 2.0, 'cone'))
    # Statue groups on the corners of the front block: at the front and on the side facades.
    for a in (-23.4, -19.0):
        for o in (-16.2, 16.2):
            p.append(part(s.box(a - 0.9, a + 0.9, o - 0.9, o + 0.9), 17.9, 18.8))
            p.append(part(s.circle(a, o, 0.8, 12), 18.8, 21.0, 2.2, 'cone'))

    outline = [s.ring(OUTLINE), s.ring(EXTENSION_OUTLINE)]
    # Its mark: the front, two pavilions with their statues and pediments, the column front and the porch.
    mark = ['..#.....#..',
            '.###...###.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##.#####.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the Sechselaeutenplatz, looking along the house to the fly tower.
    return {'o': outline, 'p': p, 'v': 154, 'g': mark}
