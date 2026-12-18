"""National Museum of Qatar, Museum Park Street, Doha (Ateliers Jean Nouvel, 2019), the "desert rose".

A pile of interlocking tilted discs that runs as a broken ring round a court, with the restored palace of Sheikh
Abdullah bin Jassim Al Thani (early 1900s) standing in the court. From photographs on Wikimedia Commons and the
English Wikipedia ("Nmoq.jpg", the pile seen across the lagoon; "Nationalmuseum Katar.jpg", the gap into the court)
and from OpenStreetMap, whose scalloped outline of the museum (way 680315530) and of the palace buildings are kept.
Published: 539 discs, 14 to 87 m across (Wallpaper*, Dezeen). Estimated from the photographs: every height (the
body about 9 m, flat roof discs from 13 to 30 m, the tallest tilted disc to about 36 m at the north end), and the
place, size and tilt of each disc, which follow the lobes of the mapped outline and not a survey: the real discs
cannot be told apart from the ground. A tilted disc is drawn as a round slab cut into strips that step up.
The palace is flat-roofed, 5 to 8 m. `along` runs north and `out` runs east, both from the pin, so a point is
written here as (east, north) in metres.
"""
import math


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def disc(e, n, r, z, t=2.0):
        """A level disc: a thin round slab whose top is at z."""
        return [part(s.circle(n, e, r, 28), z - t, z)]

    def drum(e, n, r, z0, z1):
        return [part(s.circle(n, e, r, 24), z0, z1)]

    def tilted(e, n, r, z0, z1, toward, steps=3, t=2.0):
        """A disc that rises from z0 to z1 toward a compass bearing: strips across the slope, each a step higher."""
        b = math.radians(toward)
        ux, uy = math.sin(b), math.cos(b)          # up the slope, as (east, north)
        vx, vy = uy, -ux
        out = []
        for i in range(steps):
            d0, d1 = -r + 2 * r * i / steps, -r + 2 * r * (i + 1) / steps
            edge = []
            m = 8
            for j in range(m + 1):                  # one side of the strip, then back along the other
                d = d0 + (d1 - d0) * j / m
                w = math.sqrt(max(0.0, r * r - d * d))
                edge.append((d, w))
            pts = [(e + d * ux + w * vx, n + d * uy + w * vy) for d, w in edge]
            pts += [(e + d * ux - w * vx, n + d * uy - w * vy) for d, w in reversed(edge)]
            lo = z0 + (z1 - z0) * i / steps
            hi = z0 + (z1 - z0) * (i + 1) / steps
            out.append(part(ring(pts), max(0, round(lo, 1)), round(hi + t, 1)))
        return out

    p = []
    # The body under the discs: the museum as OpenStreetMap outlines it, its scallops being the rims of the low discs.
    o = h.mapped['o']
    p.append(part(o[0], 0, 9.0))
    # The middle of the pile: drums along the ring that carry the roof discs.
    for e, n, r, z in ((-58, 108, 22, 22), (-100, 72, 17, 16), (-22, 58, 18, 20), (0, 5, 17, 17),
                       (12, -55, 17, 16), (42, -108, 18, 17), (-72, -112, 18, 15), (-82, -52, 16, 14)):
        p += drum(e, n, r, 9.0, z)
    # The north end, the tallest: wide level discs over one another, and tilted ones leaning out of the pile.
    p += disc(-58, 110, 38, 30)
    p += disc(-45, 96, 43, 24)
    p += tilted(-88, 118, 26, 6, 36, 60)
    p += disc(-104, 72, 30, 18)
    p += tilted(-118, 60, 22, 2, 22, 100)
    p += tilted(-28, 62, 30, 4, 32, 300)
    # The east side, along the lagoon.
    p += disc(-14, 34, 27, 22)
    p += disc(2, 4, 30, 19)
    p += tilted(14, -22, 24, 3, 28, 250)
    p += disc(10, -56, 28, 18)
    p += tilted(-8, -40, 20, 8, 26, 20)
    # The south-east end, by the entrance.
    p += disc(40, -106, 34, 19)
    p += tilted(58, -124, 22, 2, 27, 320)
    p += tilted(12, -118, 24, 4, 25, 70)
    # The south-west arm, beyond the gap that leads into the court.
    p += disc(-72, -112, 31, 17)
    p += tilted(-52, -128, 20, 2, 24, 300)
    p += disc(-84, -58, 28, 16)
    p += tilted(-78, -26, 24, 3, 24, 190)
    p += tilted(-56, -44, 18, 5, 23, 270)
    # The small pavilion south of the ring, two low discs.
    kiosk = [(-17.3, -170.1), (-11.5, -172.5), (-5.4, -171.7), (-0.9, -167.4), (0.2, -161.3), (-2.5, -155.7), (-8.0, -152.8),
             (-12.4, -152.4), (-18.8, -148.7), (-26.8, -150.3), (-33.6, -148.0), (-39.1, -148.9), (-43.7, -154.1),
             (-44.4, -160.2), (-42.3, -165.7), (-37.5, -169.6), (-30.3, -170.1), (-27.2, -168.3), (-21.2, -170.5)]
    p.append(part(ring(kiosk), 0, 5.0))
    # The old palace in the court, as OpenStreetMap maps its houses: flat roofs, the two large houses of two storeys.
    palace = [([(-132.8, 7.4), (-128.9, -4.5), (-111.6, 1.2), (-115.5, 13.0)], 8.0),
              ([(-146.3, -7.2), (-138.5, -29.4), (-119.7, -22.7), (-121.3, -18.1), (-126.3, -19.9), (-128.0, -15.2),
                (-138.2, -18.8), (-142.8, -6.0)], 7.0),
              ([(-179.3, 17.4), (-175.5, 4.5), (-168.6, 6.5), (-172.4, 19.5)], 5.0),
              ([(-174.5, 3.2), (-170.6, -11.2), (-165.2, -10.3), (-166.2, -6.6), (-157.7, -4.3), (-158.9, 0.0),
                (-167.9, -2.4), (-169.8, 4.5)], 5.0),
              ([(-79.8, 36.8), (-78.3, 31.6), (-92.5, 27.7), (-94.0, 33.0)], 5.0),
              ([(-75.4, 25.1), (-74.1, 20.5), (-86.3, 17.1), (-87.6, 21.6)], 5.0),
              ([(-102.3, 35.3), (-113.7, 34.5), (-112.1, 24.6), (-107.3, 25.4), (-108.1, 30.3), (-101.6, 31.3)], 5.0),
              ([(-111.8, 19.6), (-110.5, 15.0), (-102.5, 17.4), (-103.9, 22.0)], 5.0)]
    outline = [o[0], ring(kiosk)]
    for pts, top in palace:
        p.append(part(ring(pts), 0, top))
        outline.append(ring(pts))
    # Its mark on the map: level discs piled up, and one tilted disc leaning against them.
    mark = ['....######.',
            '.##########',
            '#....####..',
            '.#.........',
            '..#########',
            '...#.####..',
            '.#########.',
            '...#####...',
            '###########']
    # Seen from the lagoon and the Corniche, as in the photographs: the camera looks west-south-west.
    return {'o': outline, 'p': p, 'v': 250, 'g': mark}
