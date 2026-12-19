"""Braemhuis, Renaat Braem's own house and studio, Menegemlei 23, Deurne, Antwerp (Renaat Braem; permit January 1955,
shell February to July 1957, finished early 1958; restored 2000-2002 by Walter Slock and Willem Hulstaert).

A semi-detached brick house closing a terrace on the north side of Boekenbergpark: the street front faces north-north-
west onto the Menegemlei, the free side faces west, the garden and the park lie to the south. Sources: the Onroerend
Erfgoed inventory (relict 11305), which gives the plot (10 by 28 m), the second preliminary design as a stack of
blocks 7 m wide, 17 m deep and 8.5 m high, the L-shaped studio at the garden side, 4.5 m high and half sunk, the
living floor with a rear terrace and the top floor reduced to an L beside a roof garden closed by an open steel frame;
OpenStreetMap's footprint (way 385553444, "Woning Braem"), 6.3 m wide, 12.9 m deep on the west and 16.9 m on the east,
which matches those figures; and three photographs on Wikimedia Commons: the street front ("Deurne Braem-huis
Menegemlei 1.JPG" and "Antwerpen Menegemlei 23 voorgevel - 143372 - onroerenderfgoed.jpg": a closed brick block, the
windows stacked in the east bay, the raised garage door reached by a brick ramp, the roof-garden frame above the west
side further back, the glass entrance canopy on the west side) and the garden side at dusk ("Antwerpen Menegemlei 23 -
143251 - onroerenderfgoed.jpg": the glazed studio projecting into the garden with the terrace railing on its roof, the
living floor above, the open frame of the roof garden at the south-west corner and the bedroom block behind it).

Published: 7 m by 17 m by 8.5 m (second design), the studio's 4.5 m (partly below the garden). Estimated from the
photographs: the front block to 9.0 m with the chimney to 10.3 m, the living floor's roof at 6.3 m, the studio
projection at 3.6 m, the top-floor block 8 m deep, the bedroom wing 3 m wide, the frame 2.5 m high, the canopy and the
ramp. `along` runs east-north-east (bearing 81) along the street front from its west corner; `out` runs south-south-
east into the garden, so the front is at out 0, the rear wall at 12.9 and the studio projection's end at 16.9; the
west side is at along 0 and the party wall with no. 21 at along 6.3.
"""


def draw(h):
    s = h.site(81, 51.2002871, 4.4629086)
    part = h.part
    p = []
    W, R, P = 6.3, 12.9, 16.9            # width, rear wall, end of the studio projection
    # Studio and living floor: the whole body to the rear wall, two storeys (the studio half sunk below the garden).
    p.append(part(s.box(0, W, 0, R), 0, 6.3))
    # The studio's projection into the garden on the east, the L of the studio; its roof is the living-floor terrace.
    p.append(part(s.box(2.3, W, R, P), 0, 3.6))
    p.append(part(s.box(2.3, W, P - 0.12, P), 3.6, 4.6))
    p.append(part(s.box(2.3, 2.42, R, P), 3.6, 4.6))
    # Top floor: the closed brick block on the street, and the bedroom wing behind it along the party wall.
    p.append(part(s.box(0, W, 0, 8.0), 6.3, 9.0))
    p.append(part(s.box(3.3, W, 8.0, 11.6), 6.3, 8.9))
    # The chimney behind the front parapet.
    p.append(part(s.box(2.0, 2.9, 3.0, 3.9), 9.0, 10.3))
    # The roof garden at the south-west corner, closed by an open steel frame: posts, a railing and top rails.
    lo, hi = 6.3, 8.8
    for a, o in ((0, R), (3.3, R), (0, 10.4)):
        a0, o0 = min(max(a - 0.06, 0), W - 0.12), min(max(o - 0.06, 8.0), R - 0.12)
        p.append(part(s.box(a0, a0 + 0.12, o0, o0 + 0.12), lo, hi))
    for z0, z1 in ((lo + 0.95, lo + 1.05), (hi - 0.1, hi)):
        p.append(part(s.box(0, 0.12, 8.0, R), z0, z1))
        p.append(part(s.box(0, 3.3, R - 0.12, R), z0, z1))
    # The glass entrance canopy in the middle of the west side.
    p.append(part(s.box(-2.4, 0, 5.6, 8.4), 2.9, 3.05))
    # The brick ramp up to the raised garage door at the west of the street front, as four steps.
    for i, (o0, o1) in enumerate(((-1.0, 0), (-2.0, -1.0), (-3.0, -2.0), (-4.0, -3.0))):
        p.append(part(s.box(0.4, 3.4, o0, o1), 0, 0.9 - 0.25 * i))
    # The ground it covers: OpenStreetMap's footprint.
    o = [[4.4630354, 51.2001514], [4.4630363, 51.2001459], [4.4629788, 51.2001405], [4.4629703, 51.2001756],
         [4.4629381, 51.2001732], [4.4629086, 51.2002871], [4.4629976, 51.2002954], [4.4630354, 51.2001514]]
    # Its mark: the street front as seen from the pavement, the windows stacked in the east bay (left), the chimney,
    # the garage door over its ramp.
    mark = ['.....##....',
            '#########..',
            '#.#######..',
            '#.#######..',
            '#########..',
            '#.#######..',
            '#.#######..',
            '#########..',
            '#.##....#..',
            '#.##....#..',
            '#########..']
    # Seen from the street to the north-west: the closed front and the west side with its canopy and roof-garden frame.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
