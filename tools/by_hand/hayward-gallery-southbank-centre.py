"""Hayward Gallery, Southbank Centre, Belvedere Road, London (GLC Architects' Department: Norman Engleback with Warren
Chalk, Ron Herron, John Attenborough, Dennis Crompton; opened 1968), with the Queen Elizabeth Hall and Purcell Room
(opened 1967) that it was built with and is joined to by bridges, and the Royal Festival Hall (Leslie Martin, Robert
Matthew, Peter Moro, 1951; river front 1964), on whose auditorium the record's pin sits.

Sources: OpenStreetMap's outlines for the three (ways 25913653 Hayward Gallery, 25913652 the QEH block, 5987419 Royal
Festival Hall, and part 151768363, the hall's auditorium box); Esri World Imagery at zoom 19, from which the Hayward's
two pyramid-roofed upper galleries, its stair box and towers, the QEH auditorium's roof polygon, the Purcell Room block
and the QEH foyer's roof garden were traced; photographs on Wikimedia Commons: "View of the Hayward Gallery from
Waterloo Bridge.jpg" (the ribbed upper box, pyramids, cantilevered sculpture tray and lift tower), "Hayward from QEH
roof (14146009036).jpg" (tray on pillars over the walkway), "BFI and Hayward Gallery from Waterloo Bridge.jpg" (service
towers above the gallery roof) and "Queen Elizabeth Hall and Purcell Room.jpg" / "... 01.jpg" (the auditorium's box
overhanging the foyer, seen across the river); Wikipedia's articles (some sixty glass pyramids on the upper galleries'
roofs, three towers through the middle, three sculpture courts, the QEH's vee-shaped foyer on columns and its
auditorium cantilevered toward the river).
No height is published for any of them: all heights are estimated from the photographs, scaled by railings and the
walkway parapets: Hayward walkway level about 6 m, upper galleries 12 to 21 m, pyramids to about 22.7 m, towers 24 m;
QEH foyer roof garden about 10 m, auditorium box 20 m with its overhang's underside at about 13.5 m, Purcell Room
block about 16 m; Royal Festival Hall body 19.5 m, auditorium box to 25 m under a barrel roof to 28 m. The traced roofs
are taken as they lie in the imagery (which leans tops a few metres north); OpenStreetMap's outlines agree with them.
`along` runs east-north-east (bearing 60) with the Hayward's long sides, from the pin on the Royal Festival Hall;
`out` runs square to it, south-south-east, away from the river (negative out is toward the Thames).
"""


def draw(h):
    s = h.site(60)
    part = h.part
    def ring(pts):
        return s.ring(pts)
    p = []

    # ---- Hayward Gallery ----
    hayward = [(96.6, -18.0), (84.3, -18.2), (84.1, -14.1), (77.8, -13.9), (77.4, -3.2), (73.0, -3.4), (72.6, 8.2),
               (91.9, 8.7), (91.3, 15.1), (75.5, 15.1), (80.5, 31.3), (90.5, 29.5), (100.1, 29.3), (100.1, 31.2),
               (119.7, 31.2), (119.8, 25.8), (120.6, 21.8), (118.7, 21.2), (118.7, 19.1), (122.8, 19.0), (123.5, 10.7),
               (123.9, -7.0), (119.3, -7.2), (119.7, -15.0), (114.8, -19.2), (110.3, -13.8), (96.5, -14.0)]
    # The ground and service floors under the walkway level.
    p.append(part(ring(hayward), 0, 6.0))
    # The lower galleries at walkway level, and round them the band of cantilevered sculpture trays.
    p.append(part(s.box(75, 122, -10, 8.5), 6.0, 9.8))
    p.append(part(s.box(73, 125, -13.5, 8.5), 9.8, 12.5))
    # The south wing, lower, with the roof terrace at its south end.
    p.append(part(ring([(76, 8.5), (120, 8.5), (120, 31), (100, 31), (80.5, 31), (76.5, 15)]), 6.0, 10.5))
    # The two upper galleries: ribbed boxes, the east one larger and set further south.
    p.append(part(s.box(76, 94, -8, 3), 12.5, 21.0))
    p.append(part(s.box(104, 121, 4, 25), 10.5, 21.0))
    # Their glass pyramids, drawn as rows of ridges (the pyramids' zigzag seen from either side).
    for i in range(4):
        o0 = -8 + i * 11 / 4
        p.append(part(s.box(76.5, 93.5, o0, o0 + 11 / 4), 21.0, 22.7, 1.7, 'gabled'))
    for i in range(7):
        o0 = 4 + i * 3.0
        p.append(part(s.box(104.5, 120.5, o0, o0 + 3.0), 21.0, 22.7, 1.7, 'gabled'))
    # Between them the concrete stair box and the three towers (passenger lift, service lift, duct).
    p.append(part(s.box(94, 104, -9, 5), 12.5, 21.5))
    p.append(part(s.box(95, 98, -7, -4), 21.5, 24.0))
    p.append(part(s.box(99.5, 102.5, -3, 0), 21.5, 24.0))
    p.append(part(s.box(95.5, 98.5, 1, 4), 21.5, 24.0))
    # The lift tower with its projecting head by the Waterloo Bridge side.
    p.append(part(s.box(121, 124, -6.5, -3), 0, 17.0))
    p.append(part(s.box(121, 125.5, -7, -2.5), 17.0, 19.5))
    # The bridge to the Purcell Room block, and the walkway bridge across from Waterloo Bridge.
    p.append(part(s.box(82.5, 86, -40, -13.5), 6.5, 9.0))
    p.append(part(s.box(124, 133, -6, -2), 6.5, 8.5))

    # ---- Queen Elizabeth Hall, Purcell Room and foyer ----
    qeh = [(59.9, -35.1), (52.8, -37.5), (47.3, -49.5), (46.2, -52.6), (46.0, -57.0), (41.2, -67.4), (36.4, -70.3),
           (39.1, -78.7), (39.1, -82.7), (75.8, -95.6), (77.8, -92.4), (80.9, -88.7), (85.0, -86.7), (94.0, -86.7),
           (114.4, -78.4), (114.6, -75.9), (121.2, -74.1), (121.2, -62.4), (113.3, -60.3), (114.1, -53.3),
           (113.0, -46.9), (112.6, -40.3), (110.9, -40.1), (111.2, -31.2), (109.0, -31.4), (108.7, -29.8),
           (104.0, -28.3), (96.2, -28.8), (91.2, -30.3), (90.9, -33.0), (86.2, -33.2), (86.5, -40.5), (81.0, -40.6),
           (78.7, -36.1), (61.0, -38.2)]
    # The vee-shaped foyer on its columns, with the roof garden on top, and the back-of-house under the halls.
    p.append(part(ring(qeh), 0, 10.0))
    # The pavilion on the roof garden.
    p.append(part(ring([(49.3, -71.8), (55.5, -74.1), (58.7, -62.0), (52.8, -60.1), (44.1, -68.3)]), 10.0, 13.0))
    # The auditorium: a windowless box, its seating cantilevered out over the foyer toward the river.
    auditorium = [(81.1, -87.8), (95.0, -90.5), (117.4, -77.3), (115.2, -62.2), (100.8, -58.7), (81.9, -56.7),
                  (72.9, -61.4), (75.3, -75.0)]
    p.append(part(ring([(78, -80), (104, -83.5), (116.5, -72), (115.2, -62.2), (100.8, -58.7), (81.9, -56.7),
                        (72.9, -61.4), (75.3, -75.0)]), 0, 20.0))
    p.append(part(ring(auditorium), 13.5, 20.0))
    # Plant boxes on its roof and the dark-clad box over the stage end.
    p.append(part(s.box(86, 92, -82, -76), 20.0, 22.3))
    p.append(part(s.box(95, 101, -83, -77), 20.0, 22.3))
    p.append(part(s.box(106, 114, -74, -63), 20.0, 23.5))
    # The Purcell Room block, between the auditorium and the Hayward, with its plant enclosure.
    p.append(part(ring([(100.8, -58.7), (112.1, -57.0), (111.3, -29.5), (98.1, -30.7), (83.0, -36.2), (86.5, -53.5)]),
                  10.0, 16.0))
    p.append(part(ring([(102.8, -53.8), (111.6, -48.7), (107.9, -42.2), (99.1, -47.3)]), 16.0, 18.5))

    # ---- Royal Festival Hall (the record's pin sits on it) ----
    rfh = [(-48.3, -20.8), (-29.7, -30.8), (-15.0, -38.1), (0.4, -45.1), (19.9, -53.6), (23.5, -45.1), (29.6, -28.8),
           (48.6, 21.0), (-8.7, 49.0), (-11.0, 45.2), (-32.3, 7.8), (-35.6, 9.5), (-47.3, -10.8), (-44.0, -12.8)]
    p.append(part(ring(rfh), 0, 19.5))
    # The auditorium box above the foyers, under its copper barrel roof.
    p.append(part(ring([(-25.6, -17.8), (8.6, -34.2), (33.7, 18.2), (-0.6, 34.6)]), 19.5, 28.0, 3.0, 'round'))

    outline = [ring(hayward), ring(qeh), ring(rfh)]
    # Its mark: the Hayward's ribbed upper box under its pyramids, on the band of trays, the lift tower beside it.
    mark = ['.#.#.#.#...',
            '########...',
            '########.##',
            '########.#.',
            '########.#.',
            '###########',
            '.#######.#.',
            '.#######.#.',
            '###########']
    # Seen from Waterloo Bridge, as in the photographs: the camera looks south-west at the Hayward's east end,
    # the Queen Elizabeth Hall to its right and the Royal Festival Hall behind.
    return {'o': outline, 'p': p, 'v': 230, 'g': mark}
