"""Sydney Opera House, Bennelong Point (Jørn Utzon, 1957-73; interiors Peter Hall; engineers Ove Arup & Partners).

From three photographs on Wikimedia Commons ("Sydney Opera House - Dec 2008.jpg", from the Harbour Bridge;
"Sydney Opera House, botanic gardens 1.jpg", the east side almost in elevation; "Sydney Australia. (21339175489).jpg",
the west side from above) and OpenStreetMap, which maps the podium's outline and every shell in plan but all at one
height of 16 m. Kept from the map: the podium outline, the three axes (the Concert Hall's, the Joan Sutherland
Theatre's, which splays 22 degrees east of it, and the restaurant's), where each row of shells begins and ends, and the
shells' widths. Published: the highest shell 67 m above the sea (taken as 64 m above the forecourt), and the podium's
size, about 185 by 120 m, which the mapped outline matches. Estimated from the photographs: the podium top at 12 m,
every other shell's height as a share of the highest (the theatre's highest shell 55 m), the saddle between the
back-to-back shells, how far each peak leans out over its feet, and the pointed-arch section.

Each shell is a fan from two feet on the podium up to a ridge that climbs from a low back point to the peak, which
overhangs the mouth; it is drawn as stacked slabs, each the shell's horizontal section at the slab's foot. `along` runs
up a row's axis from the tip of its city-facing shell towards the harbour (north); `out` is across the axis, east.
The podium's frame runs with its long sides (bearing 13.3 degrees) from the pin.
"""
import math


def draw(h):
    part = h.part
    lat, lon = -33.8572, 151.21512                 # the record's pin: it stands on the Concert Hall's southern shell
    k = math.cos(math.radians(lat)) * 111320
    p = []

    # The podium: OpenStreetMap's outline, in metres east and north of the pin.
    outline = [(-58.0, -36.3), (-64.1, -61.4), (19.7, -81.3), (21.9, -73.6), (25.4, -58.7), (34.9, -60.9), (40.7, -38.3),
               (54.9, 21.3), (64.3, 34.5), (71.1, 63.2), (67.8, 67.0), (60.2, 72.0), (55.3, 74.3), (50.4, 76.1), (44.0, 77.6),
               (36.2, 78.3), (21.4, 58.6), (16.9, 59.8), (15.0, 73.8), (18.4, 74.4), (17.7, 82.8), (15.9, 93.4), (7.7, 96.3),
               (-2.5, 98.7), (-8.7, 99.4), (-15.4, 99.6), (-22.1, 99.2), (-34.5, 96.8), (-38.6, 95.4), (-42.9, 76.8),
               (-37.7, 75.7), (-42.5, 57.3), (-39.6, 41.5)]
    o = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in outline]
    o.append(o[0])
    g = h.site(13.3, lat, lon)
    flat = [g.of(c) for c in o[:-1]]                # the outline as (along, out) in the podium's frame

    def north_of(pts, a0):
        """The piece of a ring whose `along` is at least a0."""
        out = []
        for i, q in enumerate(pts):
            r = pts[(i + 1) % len(pts)]
            if q[0] >= a0:
                out.append(q)
            if (q[0] >= a0) != (r[0] >= a0):
                t = (a0 - q[0]) / (r[0] - q[0])
                out.append((a0, q[1] + t * (r[1] - q[1])))
        return out

    # The great stair at the city end climbs to the podium top, here in three broad steps; the rest of the podium is one block.
    PODIUM = 12.0
    south = min(a for a, _ in flat)
    for i in range(3):
        p.append(part(g.ring(north_of(flat, south + 2 + 11 * i)), 4.0 * i, 4.0 * (i + 1)))

    def width(s, w):
        """Half the width of a shell's pointed arch at the share s of the way up from a foot to the ridge."""
        return w * (1 - s ** 1.8) * (0.8 + 0.9 * s)

    def shell(site, feet, w, back, peak, slabs):
        """A shell as stacked slabs. feet: `along` of the two feet; back, peak: (along, height above the podium) of the
        ridge's two ends; w: the half-width of the arch at its widest."""
        (ab, hb), (ap, hp) = back, peak
        for i in range(slabs):
            # Slabs thin towards the peak; each takes the shell's section a little above its own foot.
            z0, z1 = (hp * (1 - (1 - n / slabs) ** 1.5) for n in (i, i + 1))
            z = z0 + 0.35 * (z1 - z0)
            rise = max(hb, z0)                     # the ridge's height where the slab's foot meets it, or the back's
            a0 = ab + (ap - ab) * (rise - hb) / (hp - hb)
            a1 = feet + (ap - feet) * z / hp       # the mouth's rim, leaning out from the feet to the peak
            side = []
            for j in range(6):
                s = min(1.0, z / (rise + (hp - rise) * j / 5))
                side.append((a0 + (a1 - a0) * j / 5, width(s, w)))
            wide = [q for q in side if q[1] > 0.05]
            ring = ([side[0]] if side[0][1] <= 0.05 else []) + wide + [(a, -x) for a, x in reversed(wide)]
            p.append(part(site.ring(ring), PODIUM + z0, PODIUM + z1))

    def hall(site, f, tip, south, saddle, a1, a2, a3):
        """A row of four shells: one facing the city, back to back with the highest, and two more stepping down to the
        harbour, each with its back inside the mouth of the one behind. f scales the theatre's lengths to the hall's."""
        shell(site, 25 * f, south[0], (41 * f, saddle), (0, south[1]), 6)
        shell(site, 59 * f, a1[0], (41 * f, saddle), (69 * f, a1[1]), tip)
        shell(site, 74 * f, a2[0], (60 * f, 0.55 * a2[1]), (82 * f, a2[1]), tip - 2)
        shell(site, 89 * f, a3[0], (76 * f, 0.5 * a3[1]), (96.5 * f, a3[1]), tip - 3)

    # The Concert Hall, west: the larger row, its highest shell 64 m above the forecourt.
    hall(h.site(1.8, lat - 28 / 111320, lon - 15 / k), 1.27, 8, (18, 28.5), 15.5, (25, 52.0), (23, 37.5), (20, 27.0))
    # The Joan Sutherland Theatre, east: the same four shells, smaller, on an axis that splays away to the north-east.
    hall(h.site(24.2, lat - 17 / 111320, lon + 15 / k), 1.0, 7, (15, 23.5), 13.0, (21, 43.0), (19, 31.0), (16, 22.5))
    # The Bennelong restaurant, south-west by the great stair: two small shells back to back, the larger facing the city.
    r = h.site(13.7, lat - 57 / 111320, lon - 45 / k)
    shell(r, 21, 11, (27, 6.0), (0, 15.0), 3)
    shell(r, 33, 9, (27, 6.0), (42, 11.0), 3)

    # Its mark on the map: the west side, the shells stepping down to the harbour on the left, the podium beneath.
    mark = ['.....#.....',
            '.....##....',
            '..#..###...',
            '..##.###...',
            '#.##.####.#',
            '########.##',
            '###########',
            '###########']
    # Seen from the Harbour Bridge side, as in the first photograph: the camera looks east-south-east at the west flank.
    return {'o': [o], 'p': p, 'v': 110, 'g': mark}
