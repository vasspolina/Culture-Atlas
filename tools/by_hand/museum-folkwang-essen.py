"""Museum Folkwang, Museumsplatz 1, Essen: the listed 1960 building (Werner Kreutzberger, Erich Hoesterey and Horst
Loy, built 1956 to 1960) and David Chipperfield's extension (built 2007 to 2010 where the 1983 extension stood,
opened 28 January 2010).

The museum fills the block between the Bismarckstrasse (east) and the Goethestrasse (west). Chipperfield's building is
the north part: six volumes clad in pale green glass panels on a stone plinth, set round an entrance court and smaller
courtyards, every public room on one floor. The court opens to the Bismarckstrasse by a broad stair under a glass
portico, with a tall two-storey block to each side of it and a large top-lit hall with a sawtooth roof behind. The
1960 building is the south part, facing the Kahrstrasse: a one-storey exhibition wing round two garden courtyards
(glazed roof lanterns along its west and south ranges), joined by a glass link to the administration wing with the
Karl Ernst Osthaus hall.

Sources: OpenStreetMap's outlines (relation 3707271 for the extension, with two courtyards; relation 1599239,
"Museum Folkwang, Altbau", for the 1960 building, with its two courtyards); Esri World Imagery, read in this frame,
for the volumes, the sawtooth rows and the lanterns; Wikimedia Commons photographs from the Bismarckstrasse
("Frontansicht Museum Folkwang.JPG", "Museum Folkwang, Essen 2013.jpg", "Museum Folkwang Essen-2.jpg") and of a
courtyard ("Essen Folkwangmuseum (21).jpg"). Published: the six volumes and the courtyards, galleries five to six
metres high on one floor, the sawtooth roof of the large hall. Estimated from the photographs: the plinth 2.2 m, the
two tall blocks at the street 14.5 m, the other volumes 9.5 to 12.5 m, the glass portico 8.5 m; the 1960 wing 6.5 m
with lanterns to 8 m, the administration wing 9 m. The courtyards are left open.

`along` runs north-north-east (bearing 13), with the Bismarckstrasse front; `out` runs east-south-east, towards the
street, which is at out = 30 to 45. The origin is the pin, which stands in the entrance court of the extension. The
extension runs from along = 60.6 to -86, the 1960 building from along = -86 to -168.
"""

PLINTH = 2.2


def draw(h):
    s = h.site(13)
    part = h.part
    ext = s.ring([
        (60.6, -45.2), (40.2, -45.3), (40.2, -50.9), (-15.8, -50.8), (-15.8, -45.3), (-29.8, -45.3), (-29.8, -59.2),
        (-66.3, -59.1), (-66.3, -56.4), (-85.9, -56.4), (-85.8, -47.6), (-69.0, -47.7), (-69.1, -1.5), (-85.8, -1.5),
        (-85.8, 2.7), (-77.4, 2.7), (-77.4, 27.6), (-32.6, 27.5), (-32.5, 21.9), (-7.4, 21.9), (-7.4, 30.3),
        (17.9, 30.3), (17.9, 27.4), (19.6, 27.4), (19.6, 16.2), (57.0, 16.2), (57.0, -8.5), (59.3, -8.5)])
    old = s.ring([
        (-85.8, -31.9), (-85.9, -58.6), (-135.3, -58.5), (-135.2, -2.5), (-148.6, -2.4), (-148.3, -7.9),
        (-166.3, -8.9), (-168.2, 24.6), (-150.2, 25.6), (-149.1, 5.6), (-135.2, 5.4), (-135.2, 11.2), (-85.8, 11.1),
        (-85.8, -21.5), (-83.9, -21.5), (-83.4, -19.2), (-75.3, -21.0), (-75.2, -31.3)])
    p = []

    # --- Chipperfield's extension ---
    # The two tall blocks either side of the entrance court, on the Bismarckstrasse.
    p.append(part(s.box(19.6, 57.0, -8.5, 16.2), 0, 14.5))
    p.append(part(s.box(-77.4, -32.6, -1.5, 27.6), 0, 14.5))
    # The entrance court: a terrace on the plinth, the glass portico over the stair at its street side.
    p.append(part(s.box(-7.4, 19.6, -8.5, 16.0), 0, PLINTH))
    p.append(part(s.box(-7.4, 17.9, 16.0, 30.3), 0, 8.5))
    # The lower volume south of the court, at the street.
    p.append(part(s.box(-32.6, -7.4, -15.0, 21.9), 0, 11.0))
    # The long link along the court's west side, between the hall and the tall north block.
    p.append(part(s.box(-7.4, 59.3, -15.0, -8.5), 0, 9.5))
    # The north-west volume.
    p.append(part(s.box(40.2, 60.6, -45.2, -15.0), 0, 12.5))
    # The large hall: a box with its sawtooth rows of north lights, eleven of them.
    p.append(part(s.box(-15.8, 40.2, -50.9, -15.0), 0, 9.5))
    n = 11
    step = (40.2 + 15.8) / n
    for i in range(n):
        a0 = -15.8 + i * step
        p.append(part(s.box(a0, a0 + step, -50.9, -15.0), 9.5, 11.2, 1.7, 'gabled'))
    # The volume round the west courtyard (left open at along -18.8 to -27.2, out -39.7 to -17.1).
    p.append(part(s.box(-18.8, -7.4, -45.3, -15.0), 0, 11.0))
    p.append(part(s.box(-29.8, -18.8, -45.3, -39.7), 0, 11.0))
    p.append(part(s.box(-29.8, -27.2, -39.7, -17.1), 0, 11.0))
    p.append(part(s.box(-29.8, -18.8, -17.1, -15.0), 0, 11.0))
    # The south-west galleries, top-lit, and the frame of the east courtyard (along -35.5 to -60.6, out -11.6 to -1.5).
    p.append(part(s.box(-66.3, -29.8, -59.2, -11.6), 0, 9.5))
    p.append(part(s.box(-35.5, -29.8, -11.6, -1.5), 0, 9.5))
    p.append(part(s.box(-69.1, -60.6, -11.6, -1.5), 0, 9.5))
    # Low links to the 1960 building, along the Goethestrasse side and behind the south tall block.
    p.append(part(s.box(-85.9, -66.3, -56.4, -47.6), 0, 5.0))
    p.append(part(s.box(-85.8, -69.1, -1.5, 2.7), 0, 5.0))

    # --- The 1960 building ---
    # The exhibition wing round its two courtyards (west: along -98.5 to -114.3, out -49.4 to -31.6; east: along -98.4
    # to -114.5, out -21.6 to -2.5).
    p.append(part(s.box(-98.4, -85.8, -48.0, 11.2), 0, 6.5))
    p.append(part(s.box(-135.3, -114.5, -48.0, 11.2), 0, 6.5))
    p.append(part(s.box(-114.5, -98.4, -31.6, -21.6), 0, 6.5))
    p.append(part(s.box(-114.5, -98.4, -2.5, 11.2), 0, 6.5))
    p.append(part(s.box(-114.5, -98.4, -49.4, -48.0), 0, 6.5))
    # The entrance pavilion on its north side.
    p.append(part(s.ring([(-85.8, -31.9), (-75.2, -31.3), (-75.3, -21.0), (-83.4, -19.2), (-83.9, -21.5),
                          (-85.8, -21.5)]), 0, 5.0))
    # The west range under its glazed lanterns, and the lanterns along the south range.
    p.append(part(s.box(-135.3, -85.8, -58.5, -48.0), 0, 6.5))
    p.append(part(s.box(-133.5, -87.5, -57.0, -49.5), 6.5, 8.0, 1.5, 'gabled'))
    p.append(part(s.box(-133.0, -124.0, -46.0, -24.0), 6.5, 7.8, 1.3, 'gabled'))
    p.append(part(s.box(-133.0, -124.0, -18.0, 4.0), 6.5, 7.8, 1.3, 'gabled'))
    # The glass link and the administration wing with the Karl Ernst Osthaus hall.
    p.append(part(s.box(-149.0, -135.2, -2.4, 5.5), 0, 4.5))
    p.append(part(s.ring([(-148.3, -7.9), (-166.3, -8.9), (-168.2, 24.6), (-150.2, 25.6)]), 0, 9.0))

    return {
        'o': [ext, old],
        'p': p,
        'v': 283,
        'g': [
            '.......####',
            '.......#..#',
            '###....#..#',
            '#.#....#..#',
            '#.######..#',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '###########',
        ],
    }
