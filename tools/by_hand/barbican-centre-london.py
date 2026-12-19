"""Barbican Centre, Silk Street, City of London (Chamberlin, Powell and Bon, designed from the 1960s, built 1971 to
1982, opened 3 March 1982; listed Grade II in 2001).

The arts centre is the building on the north side of the Barbican lake, under and between the estate's towers and
terraces, which are left out here (Cromwell Tower stands at its north-east corner, Shakespeare Tower to the west,
Gilbert House across the lake). Its parts, from the lake: the lakeside wing, a long front on the Lakeside Terrace with a
recessed glazed foyer, a white-tiled band, a rounded concrete balustrade, a recessed garden level and on top a row of
five white-tiled boxes between square concrete towers, with two more rows of towers behind; to the east the
conservatory, sloping glass roofs set round the theatre's fly tower, with three towers and a low restaurant block in
front of it on the terrace; behind the lakeside wing the Sculpture Court on the roof over the hall's foyers, wrapped on
three sides by Frobisher Crescent, a horseshoe of offices (now flats) with a row of barrel-vault lunettes along its
inner top edge; and on the north-east the low Silk Street entrance block, which runs along Silk Street past the stage
door.

Sources: OpenStreetMap's footprints (the arts centre way, Frobisher Crescent, the conservatory and fly-tower parts, the
three rows of towers, the white boxes and the Silk Street podium), and photographs on Wikimedia Commons: "Barbican
Centre London.jpg" and "Barbican exterior.jpg" (the lakeside front from the terrace and from across the lake),
"Barbican-arts-centre-large.jpg", "Barbican Centre (facade).jpg" (the conservatory and fly tower), "Sculpture Court
and Frobisher Crescent viewed from outside Frobisher room 6.jpg", "Barbican Centre - view from outside Silk Street
entrance 01.jpg" and "Barbican Centre (DSC07414).jpg" (towers and white boxes from Defoe Place).
Published: the fly tower 29 m and the conservatory's roofs 23 to 25 m (OpenStreetMap's heights; the theatre's grid is
33.5 m above a stage set below the terrace); the towers seven levels, Frobisher Crescent nine. Estimated from the
photographs: heights measured from the Lakeside Terrace (Silk Street is taken at the same level); the glazed foyer
4.5 m, the white band to 8.5 m, the balustrade to 10.5 m, the garden level to 13.5 m, the white boxes 13.5 to 19.5 m,
the towers 23 m, the Sculpture Court at 10.5 m, Frobisher Crescent's roof at 29 m with its lunettes to 31 m, the
conservatory's glass walls to 18.5 m under the sloping roofs, the Silk Street block 9 m. The crescent is drawn as the
circle its mapped edges fit (middle at along 18, out 45.5; radii 29.7 and 42 m) with straight arms towards the lake.

`along` runs east-south-east (bearing 110), along the lakeside front; `out` runs south-south-west, towards the lake.
The origin is the pin, on Beech Street where it passes under the estate north of the crescent; the lakeside front of
the white boxes is at out = 101, the crescent's back at out = 3.5, the conservatory's east side at along = 124.
"""
import math


def draw(h):
    s = h.site(110)
    part = h.part
    p = []

    # The Sculpture Court: the block over the hall and its foyers, inside the crescent, roofed at court level.
    court = [(-15.6, 68.6), (-15.8, 61.1), (-11.4, 60.9), (-11.7, 49.4), (-11.2, 39.9), (-9.4, 34.5), (-6.8, 29.7),
             (-3.2, 25.0), (1.3, 21.2), (6.4, 18.5), (11.2, 16.9), (15.6, 16.2), (20.3, 16.1), (25.7, 16.9),
             (30.3, 18.6), (34.6, 20.8), (38.7, 24.1), (42.7, 29.2), (45.6, 34.8), (47.1, 40.7), (47.5, 45.8),
             (47.5, 61.8), (61.5, 61.8), (61.5, 68.0), (-15.6, 68.0)]
    p.append(part(s.ring(court), 0, 10.5))

    # Frobisher Crescent: a half circle on the north with straight arms towards the lake, and its lunettes.
    ca, co = 18.0, 45.5
    p.append(part(s.arc(ca, co, 29.7, 42.0, 180, 360, 30), 0, 29.0))
    p.append(part(s.box(-24.3, -11.7, 45.4, 61.0), 0, 29.0))
    p.append(part(s.box(47.7, 61.5, 45.4, 61.8), 0, 29.0))
    p.append(part(s.arc(ca, co, 29.7, 33.0, 180, 360, 30), 29.0, 31.0))
    p.append(part(s.box(-14.8, -11.7, 45.4, 61.0), 29.0, 31.0))
    p.append(part(s.box(47.7, 50.8, 45.4, 61.8), 29.0, 31.0))
    # The link to the Beech Street highwalk at the crescent's back, at podium height.
    p.append(part(s.box(3.0, 13.5, -10.5, 6.0), 0, 9.0))

    # The lakeside wing: foyer, white band, balustrade, garden level, core behind the white boxes.
    p.append(part(s.box(-16.0, 61.7, 61.0, 97.5), 0, 4.5))
    p.append(part(s.box(-16.0, 61.7, 61.0, 100.5), 4.5, 8.5))
    p.append(part(s.box(-16.0, 61.7, 61.0, 102.5), 8.5, 10.5))
    p.append(part(s.box(-16.0, 61.7, 64.0, 95.0), 10.5, 13.5))
    p.append(part(s.box(-16.0, 61.7, 64.0, 89.5), 13.5, 18.0))
    # The five white boxes on the front, between the towers.
    for a0, a1 in ((-2.0, 5.5), (8.8, 16.0), (19.3, 26.6), (30.0, 37.4), (40.7, 47.9)):
        p.append(part(s.box(a0, a1, 89.5, 101.3), 13.5, 19.5))
    # Three rows of square towers, 10.6 m apart.
    for a in (-14.2, -3.6, 7.2, 17.8, 28.4, 39.1, 49.7):
        p.append(part(s.box(a - 1.65, a + 1.65, 90.0, 98.3), 0, 23.0))
    for a in (-14.0, -3.6, 7.1, 17.8, 28.4, 39.1, 49.7, 60.3):
        p.append(part(s.box(a - 1.65, a + 1.65, 68.7, 72.2), 0, 23.0))
        p.append(part(s.box(a - 1.65, a + 1.65, 79.4, 82.9), 0, 23.0))
    # The glazed round stair with its small dome, at the joint of wing and conservatory.
    p.append(part(s.circle(55.0, 93.8, 2.8, 16), 0, 20.0, 2.8, 'dome'))

    # The conservatory: glass walls and sloping glass roofs set round the fly tower.
    cons = [(61.5, 29.5), (72.7, 30.2), (87.4, 45.6), (89.2, 45.5), (92.9, 49.0), (123.8, 49.2), (123.8, 60.5),
            (105.6, 78.8), (93.7, 90.6), (61.5, 90.6)]
    p.append(part(s.ring(cons), 0, 25.0, 6.5, 'pyramidal'))
    fly = [(88.6, 47.0), (77.7, 46.8), (80.2, 55.5), (78.9, 56.4), (78.9, 63.8), (80.3, 64.9), (77.6, 73.6), (88.5, 73.6),
           (97.1, 65.4), (96.9, 55.1)]
    p.append(part(s.ring(fly), 0, 29.0))
    # In front of it on the terrace: three towers, lower walls between them, the restaurant block and its terrace room.
    for a0, a1 in ((69.2, 72.4), (79.7, 83.0), (90.5, 93.8)):
        p.append(part(s.box(a0, a1, 90.6, 98.4), 0, 23.0))
    for a0, a1 in ((61.9, 69.2), (72.4, 79.7), (83.0, 90.5)):
        p.append(part(s.box(a0, a1, 88.0, 97.0), 0, 17.0))
    rest = [(61.7, 96.8), (93.7, 96.8), (93.7, 90.6), (122.2, 62.1), (124.1, 63.1), (122.7, 80.8), (120.9, 82.8),
            (120.9, 86.3), (116.1, 86.3), (116.0, 94.2), (98.6, 94.3), (98.8, 104.9), (61.7, 104.8)]
    p.append(part(s.ring(rest), 0, 8.5))
    p.append(part(s.box(61.7, 98.0, 104.8, 109.5), 0, 4.5))

    # The Silk Street entrance block, from the crescent past Cromwell Tower and along Silk Street to the stage door.
    silk = [(38.8, 9.0), (33.4, 6.2), (41.6, -35.9), (47.8, -27.6), (53.9, -19.4), (55.8, -19.4), (72.8, 3.4),
            (72.8, 7.1), (76.9, 8.2), (95.6, 33.8), (98.4, 36.3), (103.6, 38.0), (156.4, 38.3), (156.3, 60.7),
            (123.8, 60.5), (123.8, 49.2), (92.1, 48.9), (53.8, 17.8), (44.7, 12.9)]
    p.append(part(s.ring(silk), 0, 9.0))

    # The ground it covers: crescent, lakeside wing, conservatory, restaurant and the Silk Street block.
    outline = [(-16.0, 102.5), (-16.0, 61.0), (-24.3, 61.0), (-24.3, 45.4)]
    for d in range(180, 292, 8):
        outline.append((ca + 42.0 * math.cos(math.radians(d)), co + 42.0 * math.sin(math.radians(d))))
    outline += [(33.4, 6.2), (41.6, -35.9), (47.8, -27.6), (53.9, -19.4), (55.8, -19.4), (72.8, 3.4), (72.8, 7.1),
                (76.9, 8.2), (95.6, 33.8), (98.4, 36.3), (103.6, 38.0), (156.4, 38.3), (156.3, 60.7), (123.8, 60.5),
                (124.1, 63.1), (122.7, 80.8), (120.9, 86.3), (116.1, 86.3), (116.0, 94.2), (98.6, 94.3), (98.8, 104.9),
                (98.0, 109.5), (61.7, 109.5), (61.7, 102.5)]
    o = s.ring(outline)

    # Its mark: the lakeside front, towers over the white boxes, the conservatory with the fly tower on the right.
    mark = ['........##.',
            '.#.#.#..##.',
            '.#.#.#.####',
            '###########',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the lake: the camera looks north-north-east at the lakeside front.
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
