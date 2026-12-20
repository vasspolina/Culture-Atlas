"""Christchurch Art Gallery Te Puna o Waiwhetū, 49 Worcester Boulevard (The Buchan Group, opened 10 May 2003).

From the panorama of the Montreal Street front (Wikimedia Commons, "Christchurch Art Gallery, Christchurch, New
Zealand.jpg"), the gallery's own photograph of the glass wall at dusk, and the gallery's figures: a wavy foyer wall of
2184 glass panels, about 75 m long and 14 m high, with a 14.4 m foyer ceiling, fronting a block of two gallery floors.
Read from left (north) to right (south) the wall runs: low stepped bays, a long curve that sweeps up to a sharp prow
over the entrance, a round drum with the entrance canopy under it, and a taller bay that turns the Worcester Boulevard
corner. The ground and the waves are OpenStreetMap's outline (way 85362908), which matches the photographs bay for bay.
Published: the glass wall's length and its 14 m height. Estimated from the photographs: the prow's tip (about 21 m),
the drum (16.5 m), the corner bay (17-18 m), the gallery block behind (16 m; OpenStreetMap says 20 and 26, but nothing
shows above the glass in the panorama), the back strip (14 m) and the canopy (5 m up).
The building is squared to north: `along` runs north from the pin, `out` runs east; Montreal Street lies at out = -67,
Worcester Boulevard at along = -103, Gloucester Street at along = 16.
"""

# OpenStreetMap's outline, metres (east, north) of the pin; the west side is the glass wave.
OUTLINE = [(24.9, -91.9), (24.9, -88.0), (24.7, -66.3), (24.6, -49.6), (24.5, -43.6), (17.5, -43.6), (17.4, -8.2),
           (17.3, 3.6), (11.5, 3.6), (-1.9, 3.5), (-1.9, 1.7), (-9.9, 1.9), (-22.0, 1.6), (-21.6, 0.9), (-21.1, -0.2),
           (-20.8, -1.9), (-20.9, -4.3), (-21.6, -6.3), (-22.5, -7.7), (-23.2, -8.2), (-23.1, -10.3), (-23.5, -12.1),
           (-24.3, -13.8), (-25.4, -15.2), (-23.5, -16.9), (-25.1, -19.0), (-26.0, -22.4), (-25.5, -25.4),
           (-23.7, -28.1), (-22.4, -29.3), (-23.9, -31.7), (-25.5, -33.2), (-27.3, -34.3), (-30.3, -35.4),
           (-31.5, -37.4), (-31.8, -38.9), (-31.6, -40.6), (-29.8, -43.0), (-31.6, -46.4), (-32.0, -47.1),
           (-34.1, -46.1), (-36.6, -50.8), (-39.4, -53.5), (-41.7, -54.9), (-39.0, -55.5), (-38.0, -56.0),
           (-38.9, -58.7), (-40.2, -66.1), (-40.3, -69.4), (-39.4, -76.9), (-38.4, -80.7), (-36.7, -84.7),
           (-34.9, -88.2), (-31.1, -93.6), (-27.9, -92.1), (-26.3, -93.9), (5.4, -92.2)]
# The gallery block behind the foyer (OpenStreetMap's building part, way 993370312).
BLOCK = [(24.7, -66.3), (15.9, -66.4), (15.9, -61.0), (10.4, -61.0), (10.3, -29.8), (-0.1, -29.8), (-0.1, -32.0),
         (-8.2, -32.1), (-8.2, -23.8), (-4.3, -23.8), (-4.3, -11.3), (2.1, -11.3), (2.1, -8.3), (17.4, -8.2),
         (17.5, -43.6), (24.5, -43.6), (24.6, -49.6)]


def clip(poly, keep, cut):
    """Sutherland-Hodgman: the part of poly where keep(p) holds; cut(a, b) is where a-b crosses the line."""
    out = []
    for i, b in enumerate(poly):
        a = poly[i - 1]
        if keep(b):
            if not keep(a):
                out.append(cut(a, b))
            out.append(b)
        elif keep(a):
            out.append(cut(a, b))
    return out


def band(y0, y1, xmax):
    """The outline between north = y0 and y1 (y0 < y1), west of east = xmax."""
    def cy(y):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y)
    def cx(x):
        return lambda a, b: (x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
    p = clip(OUTLINE, lambda q: q[1] >= y0, cy(y0))
    p = clip(p, lambda q: q[1] <= y1, cy(y1))
    return clip(p, lambda q: q[0] <= xmax, cx(xmax))


def draw(h):
    s = h.site(0)
    part = h.part
    def ring(pts):
        return s.ring([(n, e) for e, n in pts])   # along = north, out = east
    p = []
    # The whole ground floor and the back of the building, low.
    p.append(part(ring(OUTLINE), 0, 11.0))
    # The gallery block: two gallery floors over the ground.
    p.append(part(ring(BLOCK), 0, 16.0))
    # The service strip along Worcester Boulevard behind the corner bay.
    p.append(part(s.box(-92.2, -66.3, -8.0, 24.8), 0, 14.0))
    # The glass wall, in slices from north to south, each as high as the photographs show it.
    slices = [(-8.2, 1.6, 11.5), (-15.2, -8.2, 12.5), (-22.0, -15.2, 13.0), (-29.3, -22.0, 13.5),
              (-35.0, -29.3, 14.0), (-40.0, -35.0, 14.8), (-44.0, -40.0, 15.8), (-47.5, -44.0, 17.0),
              (-50.5, -47.5, 18.2), (-53.0, -50.5, 19.5), (-55.6, -53.0, 21.0),
              (-62.0, -55.6, 16.5), (-72.0, -62.0, 16.3), (-80.0, -72.0, 16.5),
              (-86.0, -80.0, 17.0), (-90.0, -86.0, 17.6), (-94.0, -90.0, 18.2)]
    for y0, y1, top in slices:
        pts = band(y0, y1, -6.0)
        if len(pts) >= 3:
            p.append(part(ring(pts), 0, top))
    # The entrance canopy, a thin disc cantilevered from the drum.
    p.append(part(s.circle(-60.0, -43.0, 6.0, 24), 4.6, 5.3))
    o = ring(OUTLINE)
    # Its mark: the glass front as seen from Montreal Street, the prow beside the drum.
    mark = ['.....#.....',
            '....##.....',
            '...###.####',
            '..####.####',
            '.##########',
            '###########',
            '###########',
            '####..#####',
            '###########']
    # The glass faces west onto Montreal Street: the camera looks east.
    return {'o': [o], 'p': p, 'v': 90, 'g': mark}
