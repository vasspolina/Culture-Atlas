"""MUVEC - Casa delle Contemporaneita, Mestre: the Fondazione Musei Civici's galleries inside the Centro Culturale
Candiani, Piazzale Luigi Candiani (Iginio Cappai and Pietro Mainardis, designed 1978 to 1979, built 1981 to 2000,
opened 2001; the galleries refitted and a red stair tower added for MUVEC, opened April 2026).

The record has no building of its own: MUVEC occupies exhibition floors of the Candiani, so this file draws the whole
Candiani block (it is not the M9 museum, which stands elsewhere in Mestre and has no drawing). OpenStreetMap maps it as
one multipolygon (relation 2918002, "Centro Culturale Candiani", building:levels 5) split into two parts: the cultural
centre on the west and the IMG multiplex on the east, with a light well. The outline is taken from that relation.
Sources: the Insula quaderno 8 article (ground floor an open covered "piazza", exhibitions on floors two and three,
conference hall, auditorium and offices on the fourth floor, 5,400 square metres); photographs on the MUVE Mestre site
(the south front across the piazza: a long white-clad bar with a band of windows raised over the open ground floor,
taller volumes behind it, the multiplex's metal-clad box to the right; a high view of the red mesh-clad stair tower
and the low pavilion with a red band along the west of the piazza, and a close view of the tower); and Esri aerial
imagery (taken before the 2026 works) for the roof plan and which parts stand higher.

Published: five storeys (ground plus four). Everything else is estimated: the raised bar at 7 to 16 m, the central
and north volumes at 19 to 22 m, the multiplex hall at 21 m over a 16 m wrap, the west pavilion at 6.5 m, the red tower
at 19 m. The tower's place (at the south end of the west pavilion, by the corner of the piazza) is read from the photos
and the aerial notch there; it is the least certain part.

`along` runs east-south-east (bearing 104), with the south front on the piazza; `out` runs south-south-west, so the
front is at out = 9 to 12, the river side at out = -44 and the piazza and the west pavilion run south to out = 60. The
origin is the pin, which stands on the south front where the centre meets the multiplex.
"""


def draw(h):
    s = h.site(104)
    part = h.part
    outline = s.ring([
        (-1.4, 10.4), (-8.6, 10.1), (-27.2, 9.2), (-31.2, 9.0), (-32.6, 43.3), (-33.0, 52.4), (-22.3, 53.1),
        (-22.7, 60.5), (-38.7, 59.4), (-37.0, 30.9), (-40.5, 30.8), (-39.6, 13.7), (-39.3, 8.6), (-42.0, 8.4),
        (-41.6, -3.9), (-38.3, -3.7), (-37.9, -15.3), (-41.0, -15.3), (-40.5, -28.6), (-36.9, -28.4), (-36.6, -34.5),
        (-40.1, -34.6), (-39.5, -46.1), (0.9, -43.7), (3.8, -43.5), (35.5, -42.3), (38.9, -41.7), (40.8, -39.7),
        (40.7, -37.2), (39.1, -33.8), (36.7, -28.1), (35.9, -23.3), (35.9, -19.4), (36.7, -15.6), (45.2, 2.7),
        (45.3, 4.6), (44.9, 6.4), (43.5, 8.1), (34.4, 11.9), (13.7, 12.8), (13.5, 10.8), (2.8, 10.2)])
    multiplex = s.ring([
        (-1.4, 10.4), (0.9, -43.7), (3.8, -43.5), (35.5, -42.3), (38.9, -41.7), (40.8, -39.7), (40.7, -37.2),
        (39.1, -33.8), (36.7, -28.1), (35.9, -23.3), (35.9, -19.4), (36.7, -15.6), (45.2, 2.7), (45.3, 4.6),
        (44.9, 6.4), (43.5, 8.1), (34.4, 11.9), (13.7, 12.8), (13.5, 10.8), (2.8, 10.2)])
    p = []

    # The cultural centre (west part).
    # Ground floor: the covered "piazza" under the bar, set back from the front, and the solid podium behind it.
    p.append(part(s.box(-30, -2, -5, 3), 0, 7))
    p.append(part(s.box(-41.5, -1, -15, -5), 0, 16))
    # Pilotis under the bar's front corners and middle.
    for a in (-40.5, -21, -2.5):
        p.append(part(s.box(a - 0.8, a + 0.8, 7.5, 8.8), 0, 7))
    # The long white bar on the piazza, raised over the open ground floor.
    p.append(part(s.ring([(-41.8, -5), (-1, -5), (-1.3, 10.3), (-8.6, 10.1), (-27.2, 9.2), (-31.2, 9.0),
                          (-39.3, 8.6), (-42.0, 8.4)]), 7, 16))
    # The central volume behind the bar (the beige top seen over the front), around the light well on its west.
    p.append(part(s.box(-21, -5, -24, -5), 0, 19))
    p.append(part(s.box(-31, -21, -15, -5), 0, 8))
    p.append(part(s.box(-19, -10, -16, -6), 19, 21))
    # The west wing and the north end on the river.
    p.append(part(s.ring([(-41.0, -15.3), (-40.5, -28.6), (-36.9, -28.4), (-36.6, -34.5), (-27, -34.5),
                          (-27, -15.3)]), 0, 18))
    p.append(part(s.ring([(-36.6, -34.5), (-40.1, -34.6), (-39.5, -46.1), (-27, -45.4), (-27, -34.5)]), 0, 14))
    p.append(part(s.box(-27, -22, -45, -24), 0, 20))
    # The tall north middle block (the space first meant for the theatre).
    p.append(part(s.ring([(-22, -45.2), (0.9, -43.7), (0.2, -27), (-22, -27)]), 0, 22))
    p.append(part(s.box(-22, -8, -27, -24), 0, 19))
    # The narrow tall wall along the multiplex.
    p.append(part(s.ring([(-8, -27), (0.2, -27), (-0.8, -5), (-8, -5)]), 0, 22))

    # The IMG multiplex (east part): the metal-clad wrap and the cinema halls standing above it.
    p.append(part(multiplex, 0, 16))
    p.append(part(s.ring([(1.5, -43), (31, -42.3), (31, 0), (-0.4, 0)]), 16, 21))
    p.append(part(s.box(3, 27, 0, 10.5), 0, 15))

    # The west pavilion along the piazza: a glazed ground floor under a red band (the raised walkway).
    p.append(part(s.ring([(-31.2, 9.0), (-32.6, 43.3), (-33.0, 52.4), (-39.0, 52.0), (-37.0, 30.9),
                          (-39.6, 13.7), (-39.3, 8.6)]), 0, 6.5))
    # The red MUVEC stair tower at the south end of the pavilion, and its foot.
    p.append(part(s.ring([(-33.0, 52.4), (-22.3, 53.1), (-22.7, 60.5), (-38.7, 59.4), (-39.0, 52.0)]), 0, 4))
    p.append(part(s.box(-33, -24.5, 52.8, 60), 0, 19))

    mark = [
        '.##........',
        '.##...###..',
        '.##.#######',
        '.##########',
        '.##.#.#.#.#',
        '.##########',
        '.##.#...#..',
        '.##.#...#..',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 14, 'g': mark}
