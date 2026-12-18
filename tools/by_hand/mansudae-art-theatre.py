"""Mansudae Art Theatre, Pyongyang (opened 1976), beside the Mansudae fountain park.

There is no published plan or height. The footprint and the parts are OpenStreetMap's (relation 8356671, named
Mansudae Art Theatre, and its 25 building parts with heights, read from the OpenStreetMap API in December 2026), turned
into metres here; the pin stands inside the main block. The photographs seen are all from the fountain park, to the
east and south-east (Wikimedia Commons: "Laika ac Mansudae Grand Theatre (11975639034).jpg", the long east front with
the mosaic at its south end; "Laika ac Mansudae Art Theater (6894875019).jpg", the mosaic and the tower above it;
"Mansudae Fountain Park and Mansudae Art Theater 2.jpg" and "... 3.jpg", the towers over the fountains). No view of
the west or north sides was found: the service wings there and the court building to the north stand as mapped.

Mapped, not measured: every plan position, and the heights 15 m (the columned storeys under the lower roof), 20 m (the
set-back top storey), 40 m (the tower over the south end), 50 m (its four corner turrets), 25 m (the box over the
middle) and 10 to 25 m for the wings; the photographs agree with them in proportion. Estimated from the photographs:
the two roof slabs that reach about 2.5 m beyond the walls, each 1.5 m thick, and the open frame between the turrets
at 44 m. The porch that the outline shows in the middle of the east front is left as ground: no photograph shows it.

`along` runs north-north-east with the east front (bearing 14.3), from the tower's end (-92) to the north end of the
main block (16) and on to the court building (22 to 111); `out` runs east-south-east, towards the fountain park: the
east front's columns are at out = 47.5, the west wall of the main block at -15.
"""

LAT, LON = 39.024113, 125.748173      # the frame's origin: the theatre's own pin, written out so a second record can share it

# The ground the building covers, as OpenStreetMap outlines it (along, out), and the open court of the north building.
OUTLINE = [(-95.0, -67.9), (-95.1, -50.3), (-92.1, -50.2), (-92.1, -22.8), (-95.9, -22.7), (-95.9, -20.3), (-98.6, -20.4),
           (-98.5, -4.0), (-94.2, -4.1), (-94.2, 29.1), (-98.8, 29.1), (-98.8, 44.8), (-94.7, 44.8), (-94.6, 47.5),
           (-90.9, 47.5), (-90.8, 50.3), (-10.7, 50.2), (-10.7, 61.8), (-6.0, 61.8), (-6.1, 65.9), (5.4, 66.0), (5.4, 61.8),
           (9.6, 61.7), (9.6, 50.2), (24.7, 50.2), (24.6, 45.5), (60.1, 45.6), (60.1, 47.0), (92.4, 47.0), (92.3, 44.0),
           (99.1, 43.9), (99.1, 30.0), (110.6, 29.9), (110.6, -3.7), (98.9, -3.8), (99.0, -20.3), (92.6, -20.3),
           (92.6, -22.2), (60.9, -22.1), (60.9, -18.3), (21.7, -18.3), (21.7, -53.6), (5.6, -53.7), (5.7, -50.3),
           (-24.5, -50.2), (-24.4, -68.0)]
COURT = [(25.8, -5.7), (25.7, -1.8), (21.7, -1.8), (21.7, 30.3), (25.5, 30.2), (25.4, 32.9), (45.7, 32.9), (45.6, 27.3),
         (59.5, 27.3), (59.4, -0.4), (46.2, -0.4), (46.2, -5.7)]
# The columned storeys under the lower roof: the main block with its terrace and colonnade.
LOWER = [(-80.5, -15.2), (-80.5, -22.7), (-95.9, -22.7), (-95.9, -20.3), (-98.6, -20.4), (-98.5, -4.0), (-94.2, -4.1),
         (-94.2, 29.1), (-98.8, 29.1), (-98.8, 44.8), (-94.7, 44.8), (-94.6, 47.5), (-13.1, 47.5), (-13.0, 50.2),
         (10.9, 50.2), (10.9, 47.5), (21.8, 47.5), (21.7, -19.9), (9.4, -19.8), (9.4, -15.2)]
# The service wings on the west side.
WEST_LOW = [(-42.0, -50.3), (-42.0, -15.2), (9.4, -15.2), (9.4, -19.8), (21.8, -19.9), (21.7, -53.6), (5.6, -53.7),
            (5.7, -50.3)]
WEST_LONG = [(-92.1, -50.2), (-95.1, -50.3), (-95.0, -67.9), (-24.4, -68.0), (-24.5, -50.2)]
# The building round a court to the north: its west and east ranges.
NORTH_WEST = [(21.7, -18.3), (60.9, -18.3), (60.9, -22.1), (92.6, -22.2), (92.6, -20.3), (99.0, -20.3), (99.0, -0.5),
              (46.2, -0.4), (46.2, -5.7), (25.8, -5.7), (25.7, -1.8), (21.7, -1.8)]
NORTH_EAST = [(21.7, 30.3), (25.5, 30.2), (25.4, 32.9), (45.7, 32.9), (45.6, 27.3), (99.1, 27.3), (99.1, 43.9),
              (92.3, 44.0), (92.4, 47.0), (60.1, 47.0), (60.1, 45.6), (21.7, 45.5)]


def draw(h):
    s = h.site(14.3, LAT, LON)
    part = h.part
    p = []
    # The main block: three columned storeys, the lower roof slab reaching past them, the set-back top storey and its slab.
    p.append(part(s.ring(LOWER), 0, 13.5))
    p.append(part(s.box(-101, 24, -18, 52.5), 13.5, 15))
    p.append(part(s.box(-92, 16.5, -15.2, 43.4), 15, 18.5))
    p.append(part(s.box(-94.5, 19, -17.5, 46), 18.5, 20))
    # The tower over the south end: 40 m, four turrets to 50 m, and the open frame between them.
    p.append(part(s.box(-82.4, -43.4, -5.8, 29.1), 0, 40))
    for a, o in ((-81.3, 23.4), (-81.3, -4.9), (-50.8, -4.3), (-51.1, 23.4)):
        p.append(part(s.box(a, a + 5.4, o, o + 4), 0, 50))
    p.append(part(s.box(-80, -46, -3.5, 26.5), 44, 45.2))
    # The plain box that stands above the roof in the middle, across the block from the entrance.
    p.append(part(s.box(-11.9, 7.4, -13.4, 33.8), 0, 25))
    # The west side: low service wings, two taller blocks against the main block, a small stepped block on the corner.
    p.append(part(s.ring(WEST_LOW), 0, 10))
    p.append(part(s.box(5.6, 21.7, -53.7, -47.2), 0, 15))
    p.append(part(s.box(-11.5, 9.4, -26.6, -15.2), 0, 23))
    p.append(part(s.box(-67.4, -46.1, -23.7, -5.8), 0, 25))
    p.append(part(s.ring(WEST_LONG), 0, 15))
    p.append(part(s.box(-92.1, -76.5, -50.3, -15.2), 0, 14))
    p.append(part(s.box(-93.5, -78.7, -66.8, -52.3), 0, 18))
    p.append(part(s.box(-90.8, -81.5, -64.2, -55), 18, 20))
    # The north building: two ranges beside its court, a taller hall across them, lower ends.
    p.append(part(s.ring(NORTH_WEST), 0, 14))
    p.append(part(s.ring(NORTH_EAST), 0, 14))
    p.append(part(s.box(59.5, 64.4, -6.6, 32.8), 0, 20))
    p.append(part(s.box(64.4, 87.4, -11.6, 37.2), 0, 25))
    p.append(part(s.box(87.4, 95.3, -9.3, 33.7), 0, 20))
    p.append(part(s.box(95.2, 110.6, -3.7, 29.9), 0, 12))
    # Its mark on the map: the east front from the fountain park, two roofs over the columns, the tower behind the south end.
    mark = ['#.#........',
            '###........',
            '###........',
            '###...##...',
            '###...##...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the fountain park: the camera looks west-north-west at the east front.
    return {'o': [s.ring(OUTLINE), s.ring(COURT)], 'p': p, 'v': 284, 'g': mark}
