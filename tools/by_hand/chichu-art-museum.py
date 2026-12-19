"""Chichu Art Museum, Naoshima (Tadao Ando, 2000-2004; opened 18 July 2004).

The museum is dug into the hilltop above the island's south coast: three levels below ground (floors at about +57.5,
+52.5 and +50.0 m above the sea in the published section, the earth cut some ten metres down), reinforced concrete,
2,573 m2 of floor on a 9,990 m2 site. Almost nothing stands above the hillside, so only that is drawn here:
- the rims of the three open courts, each a concrete parapet round a void open to the sky: the square entrance court,
  the long open-air corridor with its leaning walls, and the equilateral triangle court;
- the roofs of the three skylit rooms, which show in the lawn: Walter De Maria's room (a long roof plate with one
  rectangular skylight), the Monet room (a square frame round a glass pyramid of diffusing skylight) and James
  Turrell's Open Sky (a square curb round the opening in its ceiling);
- the cafe, the one face of the museum that stands clear: a two-storey concrete box at the south end, its glazed front
  on a terrace over the Inland Sea, its back and roof buried in the hill (lawn on top);
- the walls of the entrance ramp, which runs down from the approach path to the entrance lobby. The entrance building
  itself is sunk at the foot of the ramp with lawn on its roof, so it has no part of its own.
The buried galleries, corridors and lobby are not drawn as volumes; the outline `o` is the ground they lie under.

Sources: the Japanese government orthophoto (GSI seamlessphoto, zoom 18) for the place, size and turn of every
opening; Ando's plans of the three basement levels and his long section (reproduced in a Universite Laval study of
the building, ARC-6021, 2014), fitted to the orthophoto (six points, within 1 m) for the entrance and the cafe;
photographs on Wikimedia Commons ("Chichu Art Museum exterior open space 2025.jpg" for the cafe front, the road gate
and the view from the sea). Published: the floor area, site area, depth and levels. Measured from the orthophoto:
the triangle (17.3 m a side), the square court (11 m), the open corridor (20 m by 3.4 m), De Maria's roof (25.6 by
10.8 m), the Monet frame (12 m), Turrell's curb (6.6 m), the cafe roof (12.8 by 10 m). Estimated: the parapets
(1.1 m, the Japanese rail height round a void), the skylight curbs and pyramid, and the cafe's height (10.5 m, from the
photograph's proportions: two storeys and a deep concrete frame).

Positions are metres east (e) and north (n) of the pin, which lies in the middle of the museum, between the triangle
court and the open corridor. OpenStreetMap's footprint (way 401738807, from MLIT's 2006 public-facility data) is a rough
site boundary taking in the parking; it is not used.
"""
import math


def draw(h):
    s = h.site(0)                      # along = north, out = east
    part = h.part

    def P(e, n):
        return s.at(n, e)

    def ring(pts):
        r = [P(e, n) for e, n in pts]
        return r + [r[0]]

    def square(ce, cn, side, az):
        """Corners of a square centred at (ce, cn) whose edges run at compass bearing az and az + 90."""
        d = side / math.sqrt(2)
        return [(ce + d * math.sin(math.radians(az + 45 + 90 * i)), cn + d * math.cos(math.radians(az + 45 + 90 * i)))
                for i in range(4)]

    def rect(e0, n0, e1, n1, width):
        """Corners of a band `width` wide along the centreline (e0, n0)-(e1, n1)."""
        L = math.hypot(e1 - e0, n1 - n0)
        ue, un = (e1 - e0) / L, (n1 - n0) / L
        we, wn = un * width / 2, -ue * width / 2
        return [(e0 - we, n0 - wn), (e1 - we, n1 - wn), (e1 + we, n1 + wn), (e0 + we, n0 + wn)]

    def walls(pts, t, top, base=0.0):
        """A parapet: one thin wall inside each edge of the polygon pts, t thick."""
        ce = sum(p[0] for p in pts) / len(pts)
        cn = sum(p[1] for p in pts) / len(pts)
        out = []
        for i in range(len(pts)):
            (ae, an), (be, bn) = pts[i], pts[(i + 1) % len(pts)]
            L = math.hypot(be - ae, bn - an)
            ne, nn = -(bn - an) / L, (be - ae) / L          # a normal; turn it inward
            if (ce - ae) * ne + (cn - an) * nn < 0:
                ne, nn = -ne, -nn
            out.append(part(ring([(ae, an), (be, bn), (be + ne * t, bn + nn * t), (ae + ne * t, an + nn * t)]), base, top))
        return out

    RAIL, T = 1.1, 0.8
    p = []
    # The square entrance court, 11 m, its edges turned to 57 degrees, north of the corridor.
    p += walls(square(3.8, 29.9, 11.0, 57), T, RAIL)
    # The open-air corridor from the entrance block down to the triangle: 20 m long, 3.4 m across, at 31 degrees.
    p += walls(rect(8.8, 23.3, -1.6, 6.0, 3.4), 0.6, RAIL)
    # The triangle court, equilateral, 17.3 m a side, apex to the north.
    p += walls([(-4.3, 3.3), (4.3, -11.7), (-13.0, -11.4)], T, RAIL)
    # Walter De Maria's room: the frame round its roof, the roof plate inside it, and the skylight over the stair.
    demaria = [(-29.3, -13.3), (-3.7, -13.3), (-3.7, -24.1), (-29.3, -24.1)]
    p += walls(demaria, 0.6, 0.8)
    p.append(part(ring([(-27.8, -14.0), (-5.6, -14.0), (-5.6, -23.5), (-27.8, -23.5)]), 0, 0.5))
    p += walls([(-21.0, -17.4), (-13.3, -17.4), (-13.3, -19.9), (-21.0, -19.9)], 0.4, 1.4, 0.5)
    # The Monet room: a 12 m square frame at 30 degrees, the glass pyramid of its skylight in the middle.
    p += walls(square(-2.1, -34.9, 12.0, 30), 0.6, 0.8)
    p.append(part(ring(square(-2.1, -34.9, 6.5, 30)), 0, 1.8, 1.5, 'pyramidal'))
    # James Turrell's Open Sky: a 6.6 m curb round the 3.6 m opening in the ceiling.
    p += walls(square(18.2, -14.8, 6.6, 56), 1.5, 1.2)
    # The cafe at the south end: the two-storey box whose front faces the sea, its terrace, and the stepped walls
    # that hold the hill to its west.
    p.append(part(ring([(-2.5, -41.0), (10.3, -41.0), (10.3, -51.0), (-2.5, -51.0)]), 0, 10.5))
    p.append(part(ring([(-3.5, -51.0), (13.5, -51.0), (13.5, -54.0), (-3.5, -54.0)]), 0, 0.6))
    p.append(part(ring([(-8.0, -44.0), (-2.5, -44.0), (-2.5, -50.0), (-8.0, -50.0)]), 0, 4.0))
    # The entrance ramp: two walls from the approach path down to the entrance lobby.
    p += walls(rect(-4.7, 54.7, 0.5, 42.9, 2.6), 0.4, RAIL)[0::2]

    # The ground the museum lies under: round the entrance block, the courts, the galleries and the cafe.
    o = ring([(-4.5, 55.5), (8.5, 48.0), (22.5, 38.5), (14.0, 22.0), (31.0, -5.5), (24.5, -15.8), (10.5, -40.5),
              (13.5, -54.0), (-8.0, -54.0), (-11.0, -37.0), (-29.8, -24.6), (-29.8, -12.8), (-14.5, -11.0),
              (-6.0, 5.5), (-4.5, 21.5), (-4.0, 33.0), (2.0, 43.5)])
    # Its mark: the openings as seen from the air, north at the top: the square court, the corridor, the triangle with
    # Turrell's curb beside it, De Maria's roof and the Monet frame.
    mark = ['.....###...',
            '.....#.#...',
            '.....###...',
            '....#......',
            '...#.......',
            '...#.......',
            '..#.#...#..',
            '.#####.....',
            '#####......',
            '#...#.##...',
            '#####.##...']
    # Seen as a visitor comes in from the north: over the entrance court and the corridor, down the line of the courts
    # to the cafe and the sea (a view from the south puts the cafe box in front of the Monet room).
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
