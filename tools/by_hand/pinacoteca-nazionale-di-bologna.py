"""Pinacoteca Nazionale di Bologna, via delle Belle Arti 56, in the former Jesuit novitiate of Sant'Ignazio, which it
shares with the Accademia di Belle Arti (no. 54). The novitiate was built from 1670 to 1685, its church by Alfonso
Torreggiani from 1728 to 1735 (partly demolished in the early 1800s; the Accademia's aula magna now); the gallery moved
in from 1803. Edoardo Collamarini added a wing in 1914 to 1920, a corridor leading to a large octagonal hall; Leone
Pancaldi rebuilt the galleries from the 1960s to 1974. Sources: the Pinacoteca's history page, Italian Wikipedia, the
Comune di Bologna portico page, photographs on Wikimedia Commons ("Bologna - Pinacoteca nazionale di Bologna (outside)",
the portico front from the east corner; "Pinacoteca Bologna - cortile interno" and "Pinacoteca di Bologna Esterno", the
cloister with the Terribilia cistern, the bell-cote on its west range and the drum of the church behind it) and Esri
aerial imagery.

OpenStreetMap maps the complex as several pieces that agree with the aerial and are used here for positions: the
Pinacoteca relation 2005837 (the ranges round the cloister and the west wing, with the church's round drum as a hole,
way 148753545), the portico strips along the street (148753390, 148753253), the west range of the cloister
(148753012), the long top-lit gallery range behind (148753037), and the Collamarini wing along via de Rolandis
(148753462, 148753371, 148753461) ending in the block with the octagonal lantern (148753568, lantern 148753573).
What is drawn: the portico front and the ranges round the cloister (about 30 by 23 m), the church drum with its low
faceted dome and lantern in the west wing, the bell-cote on the cloister's west range, the gallery range with its roof
lights, the low links on the open west court, and the Collamarini wing with its octagonal hall. Left out: the separate
buildings north of the gallery range (the Accademia's theatre and others), the Ala Irnerio, and the buildings west of
the church wing along the street (no. 52), which could not be shown to belong to the novitiate.

No heights are published. Estimated from the photographs (storeys, people, the 4 m portico bays): the cloister ranges
at about 17 m to the eaves (four storeys), the street front at 16 m, the gallery range at 20 m, the drum to 22 m with
its dome to 26 m. Estimated without a photograph showing them: the Collamarini corridor (13 m) and the octagonal hall
block (14 m, lantern to 19.5 m).

`along` runs west-north-west along via delle Belle Arti (bearing 286) from the east corner of the portico (0) to the end
of the church wing (70); `out` runs north-north-east, into the block: the portico front at out = -4.5 to -10, the
cloister from 10 to 33, the back of the gallery range at 49, the octagonal hall at 85 to 103.
"""


def draw(h):
    s = h.site(286, 44.497679, 11.353668)
    part = h.part
    p = []
    ring = s.ring
    # The front on via delle Belle Arti: the portico and the south range of the cloister under one roof.
    p.append(part(ring([(0, -4.5), (49, -7.6), (49, 10), (0, 10)]), 0, 19.5, 3.5, 'hipped'))
    # The ranges round the cloister: east, west (with the bell-cote) and the narrow north range.
    p.append(part(s.box(7.5, 13.4, 0, 39), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.box(43.6, 49.7, 10, 38), 0, 20.0, 3.0, 'hipped'))
    p.append(part(s.box(8.0, 49.6, 33, 39), 0, 20.0, 2.0, 'hipped'))
    p.append(part(s.box(45.2, 47.8, 20.2, 22.8), 17.0, 23.5, 1.5, 'pyramidal'))
    # The church wing at the west end of the front, round the drum of Sant'Ignazio.
    p.append(part(ring([(49, -7.6), (69.5, -10.3), (70.1, 7.7), (70.3, 16.3), (65.9, 16.6), (65.9, 24.3),
                        (49.7, 24.9), (49, 10)]), 0, 19.5, 3.5, 'hipped'))
    p.append(part(s.circle(60.0, 6.5, 8.0, 8), 0, 22.0))
    p.append(part(s.circle(60.0, 6.5, 7.6, 8), 22.0, 26.0, 4.0, 'dome'))
    p.append(part(s.circle(60.0, 6.5, 1.8, 8), 25.0, 28.0, 1.0, 'pyramidal'))
    # Low links along the open court west of the cloister.
    p.append(part(s.box(65.9, 70.3, 16.4, 24.3), 0, 10.0))
    p.append(part(s.box(56.0, 70.6, 34.7, 37.8), 0, 7.0))
    p.append(part(s.box(70.5, 85.2, 33.6, 37.8), 0, 7.0))
    # The long gallery range behind, flat-roofed, with its row of roof lights.
    p.append(part(ring([(6.7, 38.9), (49.7, 38.8), (49.6, 37.9), (85.4, 37.7), (85.0, 33.6), (99.6, 33.3),
                        (100.4, 48.8), (6.8, 49.0)]), 0, 20.0))
    for a in (14, 24, 34, 44, 54, 64, 74, 84, 93):
        p.append(part(s.box(a, a + 5, 42, 46), 20.0, 21.2))
    # The Collamarini wing along via de Rolandis: the corner block, the corridor, the octagonal hall and its lantern.
    p.append(part(ring([(0, 0), (7.5, -0.1), (8.0, 38.9), (6.7, 38.9), (6.8, 49), (0.8, 49)]), 0, 19.5, 2.5, 'hipped'))
    p.append(part(s.box(0.8, 13.1, 49, 85.1), 0, 15.5, 2.5, 'hipped'))
    p.append(part(ring([(2.2, 85.0), (15.6, 85.2), (20.1, 90.3), (20.1, 103.5), (2.4, 102.7)]), 0, 17.0, 3.0, 'hipped'))
    p.append(part(s.circle(11.2, 93.9, 4.2, 8), 14.0, 19.5, 2.0, 'pyramidal'))
    outline = ring([(0, -4.5), (49, -7.6), (69.5, -10.3), (70.1, 7.7), (70.3, 16.3), (65.9, 16.6), (65.9, 24.3),
                    (49.7, 24.9), (49.7, 34.7), (70.5, 34.7), (70.5, 33.6), (99.6, 33.3), (100.4, 48.8), (13.1, 49.2),
                    (13.4, 85.2), (15.6, 85.2), (20.1, 90.3), (20.1, 103.5), (2.4, 102.7), (0.8, 49), (0, 0)])
    court = ring([(13.3, 10.1), (43.6, 10.1), (43.7, 32.8), (13.6, 33.2)])
    # Its mark: the portico front on via delle Belle Arti, the drum and dome of the church rising at its west end.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#####......',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from via delle Belle Arti: the front faces south-south-west, so the camera looks north-north-east.
    return {'o': [outline, court], 'p': p, 'v': 16, 'g': mark}
