"""Tel Aviv Museum of Art, 27 Shaul HaMelech Boulevard: the main building (Dan Eitan and Yitzhak Yashar, 1966-1971)
and the Herta and Paul Amir Building to its west (Preston Scott Cohen, opened 2011).

Sources: OpenStreetMap's mapping of the complex (the museum's multipolygon and its building parts, which line up with
aerial imagery); an Esri World Imagery view of the roofs; photographs on Wikimedia Commons ("TelAM.jpg", the main
building from the entry plaza; "Tel Aviv-Yafo (12275871006).jpg", "Preston Scott Cohen-Herta and Paul Amir
Building-Tel Aviv Museum of Art.jpg" and "Herta and Paul Amir Building-Tel Aviv Museum of Art-2.jpg", the Amir
building from the south and south-west); Dezeen and Architectural Record on the Amir building.

Main building: a cluster of square gallery blocks with skylit roofs, a taller middle block and four concrete stair
towers, its stone-clad front to the plaza on the south-south-east. The outlines are OpenStreetMap's; the heights are
estimated from the photograph (the stone front about 13.5 m, the middle block 16.5 m, the towers 20.5 m).
Amir building: a triangular plot (published: about 4,500 m2) with two storeys above ground and three below; the
"Lightfall" atrium is 26 m high from the lowest level (published) and shows on the roof as a diamond skylight. The
outline is OpenStreetMap's and fits the roof on the aerial view. Above ground it reads as one faceted box cantilevered
over a recessed, faceted plinth; the plinth's 5.5 m, the 16 m main roof (the entrance's opening is about 0.4 of the
front's height in the photographs), the lower north roof (14.5 m), the east band (13.5 m) and the raised block at
the north tip are estimates from the photographs and the aerial view, which also places the diamond, the skylight
strip and the north block.

Positions are in metres east (e) and north (n) of the record's pin, which stands on the main building's middle block.
"""


def draw(h):
    import math
    lat, lon = h.pin
    k = math.cos(math.radians(lat)) * 111320

    def ll(pts):
        r = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def part(pts, base, top, roof=0, shape=''):
        return h.part(ll(pts), base, top, roof, shape)

    def clip(pts, a, b, lo=None, hi=None):
        """The piece of a polygon lying between lo and hi metres to the left of the line from a to b."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy)
        def dist(q):
            return (dx * (q[1] - a[1]) - dy * (q[0] - a[0])) / ln
        for f in ([lambda q: dist(q) - lo] if lo is not None else []) + ([lambda q: hi - dist(q)] if hi is not None else []):
            out = []
            for i, q in enumerate(pts):
                r = pts[i - 1]
                fq, fr = f(q), f(r)
                if (fq >= 0) != (fr >= 0):
                    t = fr / (fr - fq)
                    out.append((r[0] + t * (q[0] - r[0]), r[1] + t * (q[1] - r[1])))
                if fq >= 0:
                    out.append(q)
            pts = out
        return pts

    p = []
    # ---- The main building (1971), outlines as OpenStreetMap maps them.
    front = [(-8.0, -35.0), (20.0, -24.2), (27.1, -21.5), (19.7, -2.3), (18.8, 0.0), (-2.0, -7.7), (-16.4, -13.3)]
    middle = [(-10.8, 14.8), (-5.0, -0.3), (-4.3, -1.9), (-2.3, -7.0), (-2.0, -7.7), (-1.0, -10.3), (19.7, -2.3),
              (21.1, -1.7), (25.9, 0.2), (26.6, 0.4), (29.7, 1.6), (21.7, 22.2), (21.3, 23.1), (19.9, 26.8),
              (16.8, 25.6), (-8.4, 15.8)]
    west = [(-36.5, 26.5), (-26.6, 1.5), (-23.1, -7.4), (-5.0, -0.3), (-2.3, 0.8), (-8.4, 15.8), (-15.8, 34.7)]
    rich = [(-47.9, -6.9), (-35.9, -2.1), (-26.6, 1.5), (-36.5, 26.5), (-57.7, 18.1)]
    jaglom = [(18.6, 21.0), (26.6, 0.4), (32.1, -13.7), (53.0, -5.5), (39.5, 29.1), (21.7, 22.2)]
    north = [(-10.2, 42.8), (-3.1, 25.3), (-2.1, 22.6), (-1.7, 21.8), (32.6, 35.6), (24.1, 56.6)]
    canopy = [(-35.9, -2.1), (-32.3, -11.1), (-23.1, -7.4), (-26.6, 1.5)]
    towers = [[(-14.5, -5.9), (-15.5, -7.4), (-14.3, -10.6), (-12.5, -11.0), (-2.3, -7.0), (0.4, -5.9), (-1.7, -0.7), (-4.3, -1.9)],
              [(23.9, -8.9), (25.6, -10.3), (28.6, -9.1), (28.8, -7.2), (25.9, 0.2), (25.0, 2.4), (20.2, 0.5), (21.1, -1.7)],
              [(30.7, 26.8), (32.0, 28.5), (30.9, 31.5), (28.7, 31.9), (16.2, 26.9), (16.8, 25.6), (18.3, 22.0), (21.3, 23.1)],
              [(-3.7, 25.0), (-2.6, 22.4), (-2.3, 21.5), (-7.5, 19.5), (-11.9, 30.5), (-11.5, 32.7), (-8.4, 33.9), (-6.7, 32.6)]]
    # The stone front to the plaza: glazed and set back on the ground floor, a closed box above.
    p.append(part(clip(front, (-8.0, -35.0), (27.1, -21.5), lo=3.0), 0, 4.5))
    p.append(part(front, 4.5, 13.5))
    # The gallery blocks round it, the taller middle block behind the front, and the low canopy at the west corner.
    p.append(part(middle, 0, 16.5))
    p.append(part(west, 0, 13.5))
    p.append(part(rich, 0, 12.0))
    p.append(part(jaglom, 0, 13.5))
    p.append(part(north, 0, 13.5))
    p.append(part(canopy, 3.0, 4.0))
    # The four concrete stair towers standing above the roofs.
    for t in towers:
        p.append(part(t, 0, 20.5))

    # ---- The Herta and Paul Amir Building (2011): the triangle west of the main building.
    amir = [(-73.4, 17.7), (-83.4, 13.9), (-91.2, -3.6), (-107.6, -40.4), (-112.7, -70.1), (-96.3, -71.1),
            (-82.7, -66.4), (-66.6, -60.9), (-40.9, -55.1)]
    cx = sum(e for e, n in amir) / len(amir)
    cy = sum(n for e, n in amir) / len(amir)
    # The faceted plinth, drawn in under the cantilevered box.
    p.append(part([(cx + (e - cx) * 0.88, cy + (n - cy) * 0.88) for e, n in amir], 0, 5.5))
    p.append(part(amir, 5.5, 12.5))
    # The roof: a band along the east edge set lower, then a high south roof and a lower north roof either side of a
    # strip of skylights that crosses the triangle.
    se, apex = (-40.9, -55.1), (-73.4, 17.7)
    sky_w, sky_e = (-97.1, -30.0), (-57.8, -20.9)
    band = clip(amir, se, apex, hi=8.0)                 # within 8 m of the east edge
    rest = clip(amir, se, apex, lo=8.0)
    p.append(part(band, 12.5, 13.5))
    p.append(part(clip(rest, sky_w, sky_e, hi=0.0), 12.5, 16.0))                # south of the strip
    p.append(part(clip(rest, sky_w, sky_e, lo=3.5), 12.5, 14.5))                # north of it
    strip = clip(rest, sky_w, sky_e, lo=0.0, hi=3.5)
    p.append(part(strip, 12.5, 15.0))
    # The Lightfall's diamond skylight on the south roof, and the raised block at the north tip.
    p.append(part([(-66.1, -29.9), (-65.1, -45.5), (-76.2, -62.0), (-81.0, -43.6)], 16.0, 16.8))
    p.append(part([(-77.5, 8.9), (-71.1, 13.3), (-64.2, -5.7), (-68.0, -7.6)], 14.5, 17.5))

    # The ground: the museum's outline as OpenStreetMap maps it (the main building, its north block, the Amir building).
    o = [ll([(-57.7, 18.1), (-47.9, -6.9), (-35.9, -2.1), (-26.6, 1.5), (-23.1, -7.4), (-5.0, -0.3), (-4.3, -1.9),
             (-14.5, -5.9), (-15.5, -7.4), (-14.3, -10.6), (-12.5, -11.0), (-2.3, -7.0), (-2.0, -7.7), (-16.4, -13.3),
             (-8.0, -35.0), (20.0, -24.2), (27.1, -21.5), (19.7, -2.3), (21.1, -1.7), (23.9, -8.9), (25.6, -10.3),
             (28.6, -9.1), (28.8, -7.2), (25.9, 0.2), (26.6, 0.4), (32.1, -13.7), (53.0, -5.5), (39.5, 29.1),
             (21.7, 22.2), (21.3, 23.1), (30.7, 26.8), (32.0, 28.5), (30.9, 31.5), (28.7, 31.9), (16.2, 26.9),
             (16.8, 25.6), (-8.4, 15.8), (-15.8, 34.7), (-36.5, 26.5)]),
         ll([(-11.5, 32.7), (-8.4, 33.9), (-6.7, 32.6), (-3.7, 25.0), (-3.1, 25.3), (-10.2, 42.8), (24.1, 56.6),
             (32.6, 35.6), (-1.7, 21.8), (-2.1, 22.6), (-2.6, 22.4), (-2.3, 21.5), (-7.5, 19.5), (-11.9, 30.5)]),
         ll(amir)]
    # Its mark: the Amir building's south front, a closed box over the faceted plinth with the entrance cut into it.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '.##.###.#..',
            '..#.#.#.#..',
            '..##...##..',
            '..#######..']
    # Seen from the entry plaza and Shaul HaMelech Boulevard: the camera looks north-north-west at both fronts.
    return {'o': o, 'p': p, 'v': 340, 'g': mark}
