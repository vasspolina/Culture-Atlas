"""Hammer Museum, 10899 Wilshire Boulevard, Westwood, Los Angeles (Edward Larrabee Barnes, opened 1990; Billy Wilder
Theater 2006, John V. Tunney Bridge 2015 and the Wilshire corner entrance 2023 by Michael Maltzan), with the Occidental
Petroleum tower (Claud Beelman, 1960 to 1962) whose ground floor on Wilshire the museum now takes in.

There is no mapped file. OpenStreetMap (relation 6317798, 'Hammer Museum') outlines the museum well: a block between
Westwood Boulevard, Lindbrook Drive and Glendon Avenue around an open courtyard, with the Tunney Bridge across it, but
gives no height; the tower on Wilshire is a separate way (1313397052, 18 levels, no height). Both outlines are kept
as OpenStreetMap draws them; they match an aerial view (Esri World Imagery, undated) to about two metres. Sources: that
aerial view; photographs on Wikimedia Commons (the Westwood and Lindbrook corner, June 2012; the Lindbrook front,
September 2024; the tower from Wilshire); Wikipedia and UCLA for the dates; LA Business Journal for 15 storeys.

Published: the dates, the tower's 15 office storeys. Estimated: the museum's marble walls 15 m (against people and the
garage entrance in the photographs); the tower's main roof 62 m (its width on the photographs and its storey count),
with a recessed two-storey glass base 8 m high on Wilshire and Westwood; the bridge at 6.5 to 8 m; the two
rectangular skylight frames on the gallery roof (traced from the aerial view) 1.5 m above it. Not drawn: the trees and the curved
paving of the courtyard, the canopy on the tower roof seen in 2024.

`along` runs east-north-east with Wilshire (bearing 72), from Westwood Boulevard to Glendon Avenue; `out` runs
south-south-east, towards Wilshire. The frame's origin is the pin, on the bridge.
"""

LAT, LON = 34.059466, -118.443754
# Aerial tile pixels (Esri, zoom 19, x 89646..89649, y 209330..209333): the pin is at (455.9, 521.0), 0.2475 m each.
M_PX = 0.2475


def draw(h):
    s = h.site(72, LAT, LON)
    part = h.part

    museum = [[-118.4439711, 34.0591492], [-118.4440635, 34.0592463], [-118.4443471, 34.0595374],
              [-118.4443151, 34.0595469], [-118.4443261, 34.0595782], [-118.4438295, 34.0597125],
              [-118.4435856, 34.0597771], [-118.4435735, 34.0597529], [-118.4435387, 34.0597594],
              [-118.4432641, 34.0594947], [-118.4431222, 34.0593748], [-118.4439711, 34.0591492]]
    court = [[-118.4436491, 34.0593313], [-118.4436837, 34.0594224], [-118.4437091, 34.0594892],
             [-118.4435972, 34.0595186], [-118.4436557, 34.0596726], [-118.4438775, 34.0596142],
             [-118.4438306, 34.0594907], [-118.4438172, 34.0594555], [-118.4439321, 34.0594253],
             [-118.4438739, 34.0592722], [-118.4436491, 34.0593313]]
    bridge = [[-118.4438306, 34.0594907], [-118.4437996, 34.0594795], [-118.4437812, 34.0594775],
              [-118.4437632, 34.0594766], [-118.4437488, 34.0594773], [-118.4437363, 34.05948],
              [-118.4437091, 34.0594892], [-118.4436837, 34.0594224], [-118.4437107, 34.0594357],
              [-118.443733, 34.0594437], [-118.4437502, 34.0594479], [-118.4437687, 34.0594511],
              [-118.4437917, 34.0594536], [-118.4438172, 34.0594555], [-118.4438306, 34.0594907]]
    tower = [[-118.4439258, 34.0591456], [-118.4438774, 34.0590227], [-118.4438657, 34.0589927],
             [-118.4430615, 34.0592099], [-118.4431216, 34.0593627], [-118.4439258, 34.0591456]]

    p = []
    # The museum: two floors of galleries behind striped grey and white marble, round the open courtyard.
    p.append([[museum, court], 0, 15.0, 0, 'flat', None, 0])
    # The Tunney Bridge across the courtyard, between the upper galleries.
    p.append(part(bridge, 6.5, 8.0))

    # Skylight frames on the gallery roof: bands about 2.5 m wide round two rectangles, traced corner by corner from
    # the aerial view and moved by (9, 5) pixels to sit on the mapped outline as the photograph's roof edge does.
    k = s.k

    def px(x, y):
        return (LON + (x + 9 - 455.9) * M_PX / k, LAT + (521.0 - y - 5) * M_PX / 111320)

    def frame(corners, band=2.5):
        f = h.site(72, *reversed(px(*corners[0])))
        q = [f.of(px(x, y)) for x, y in corners]
        cx, cy = sum(a for a, _ in q) / 4, sum(o for _, o in q) / 4
        def shrink(a, o):
            d = ((a - cx) ** 2 + (o - cy) ** 2) ** 0.5
            return (a - (a - cx) * band * 1.41 / d, o - (o - cy) * band * 1.41 / d)
        outer = f.ring(q)
        inner = f.ring([shrink(a, o) for a, o in q])
        p.append([[outer, inner], 15.0, 16.5, 0, 'flat', None, 0])

    frame([(266, 462), (366, 431), (384, 490), (285, 521)])
    frame([(297.5, 527.5), (345, 514), (364, 575), (320, 589)])

    # The Occidental tower: a recessed dark glass base (now the museum's Wilshire front), then the white marble shaft.
    a = [s.of(c) for c in tower[:-1]]
    a0 = min(x for x, _ in a)
    a1 = max(x for x, _ in a)
    o0 = min(y for _, y in a)
    o1 = max(y for _, y in a)
    p.append(part(s.box(a0 + 2.5, a1 - 0.5, o0 + 0.5, o1 - 2.5), 0, 8.0))
    p.append(part(tower, 8.0, 62.0))
    # Plant on the roof, in the middle (fans on the aerial view).
    m = (a0 + a1) / 2
    p.append(part(s.box(m - 9, m + 9, o0 + 4, o1 - 4), 62.0, 64.5))

    return {
        'o': [museum, tower],
        'p': p,
        'v': 50,   # from the Wilshire and Westwood corner: the long marble wall on Westwood and the tower on Wilshire
        'g': ['......###..',
              '......###..',
              '......###..',
              '......###..',
              '......###..',
              '......###..',
              '#########..',
              '#.......##.',
              '#########..',
              '#.......##.',
              '#########..'],
    }
