"""Museo Archeologico Nazionale "Mario Torelli", Venosa: the castle of Pirro del Balzo, which the museum fills. Four round
towers stand on round bastions joined by low curtain walls; two ranges close the court on the town side, walls the other two.

`along` runs north, `out` runs east, from the record's pin. Ground = the floor of the dry ditch (411.5 m above sea), where the walls
stand; the piazza (418 m) is 6.5 m higher and the bridge over the ditch is left out.

Measured: every corner and the tops of the towers, terraces, court, gatehouse and the north-west range are the Region of Basilicata's
surveyed building volumes and spot levels (rsdi.regione.basilicata.it): west tower 441.8 m above sea, north tower 437.8, south tower
431.6, east tower 430.1, terraces 423.3, gatehouse 426.2, court 420.6, wall of the north-west range 434.4.
From two aerial photographs fitted to those levels (within about 1.5 m): the eaves of both ranges and the ridge of the north-east range.
The same pictures show that the roof over the north-west range is one plane falling away from the court.
Estimated: the height of the two court walls (3 m above the terraces), the depth of the west tower's crown.
The bastions' walls lean out by about 1.5 m towards the ditch; they are drawn upright on the line of their tops.
"""


def draw(h):
    s = h.site(0, 40.961174, 15.818033)
    part = h.part
    outer = [(24.2, 26.5), (21.3, 30), (16.1, 37.1), (6, 49.5), (8, 51.1), (9.4, 55.9), (8.5, 61.5), (5.4, 66.6), (.4, 69.8), (-5.4, 70.7),
             (-10.3, 69.5), (-15, 65.8), (-17.8, 60.1), (-17.9, 53.8), (-17.3, 53), (-31.6, 41.4), (-33.1, 43.3), (-35.5, 41.4), (-33.8, 39.3),
             (-36.1, 37.5), (-37.7, 39.5), (-40, 37.7), (-38.6, 35.9), (-39.9, 34.8), (-40.4, 35.4), (-45.9, 36.9), (-51.4, 35.7), (-56.4, 32.2),
             (-59.6, 26.7), (-60.2, 21.2), (-58.6, 16), (-54.3, 11.2), (-49.1, 8.9), (-40.9, 9.2), (-31.7, -2.4), (-33.2, -3.7), (-31.9, -5.2),
             (-30.2, -3.7), (-28.5, -5.8), (-30.4, -7.4), (-29.3, -8.8), (-27.6, -7.6), (-23, -13.3), (-24.9, -17.6), (-25.3, -22.1), (-23, -26.1),
             (-19.2, -29.5), (-15.1, -30.9), (-10.6, -30.6), (-5.5, -27.6), (-3, -24.5), (-2, -20.2), (-1.9, -15.3), (20.2, 3), (24, 1.4), (27.1, .5),
             (32.7, .7), (37.5, 3.3), (41.2, 8.5), (42.3, 14.5), (40.9, 20), (37.1, 24.8), (31.7, 27.6), (25.5, 27.6)]
    sw, we, no, ea = (-38.6, 21.6), (-17, -4.3), (11.1, 17.2), (-12.1, 43.8)     # the court's corners: south, west, north, east
    a, b, c = (-11, -13.1), (29.8, 19.2), (23.9, 26.9)                          # the north-west range's outer wall, and its end
    d = (.7, 53.5)                                                             # the north-east range's far outer corner
    ter, court = 11.8, 9.1
    i = 35                                                                    # the curtain's corner nearest the court, where the ring turns in
    p = [part(s.ring(outer), 0, court),
         part(s.ring(outer[:i + 1] + [sw, ea, no, we, sw] + outer[i:]), court, ter)]
    # the four towers; the west one has a projecting crown
    p += [part(s.circle(-13.8, -19.5, 7), 0, 27.3), part(s.circle(-13.8, -19.5, 7.8), 27.3, 30.3),
          part(s.circle(28.4, 13.9, 6.5), 0, 26.3),
          part(s.circle(-46, 22.5, 6.9), 0, 20.1),
          part(s.circle(-6, 56, 6.9), 0, 18.6)]
    # the north-west range, its roof falling to the town
    p += [part(s.ring([a, b, c, we]), 0, 18.9), s.slope([a, b], [we, c], 18.9, 22.9)]
    # the north-east range
    p += [part(s.ring([no, c, d, ea]), 0, 19.4), part(s.ring([no, c, d, ea]), 19.4, 22.4, 3, 'gabled')]
    # the gatehouse
    p.append(part(s.ring([(16.1, 37.1), (21.3, 30), (23.8, 32), (18.2, 38.9)]), 0, 14.7))
    # the two walls that close the court
    mid = (-20, 20)
    for g, k in ((sw, we), (sw, ea)):
        f = s.front(g, k, mid)
        p.append(part(f(0, f.long, -1.2, 0), court, 14.8))
    return {'o': [s.ring(outer)], 'p': p, 'v': 220, 'g': [
        '..###......',
        '..###......',
        '..###...###',
        '..###...###',
        '..###...###',
        '..#########',
        '..#########',
        '###########',
        '#######.###',
        '#######.###',
        '#######.###']}
