"""Lincoln Center for the Performing Arts, New York: the main campus around Josie Robertson Plaza, between Columbus and
Amsterdam Avenues, 62nd and 65th Streets (master plan Wallace K. Harrison, built 1959 to 1969).

One drawing of the buildings that frame the plaza, shared with the Metropolitan Opera and the New York Philharmonic,
whose records stand in the same campus and reuse this file unchanged (a building drawn twice doubles its walls):
- the Metropolitan Opera House (Wallace K. Harrison, 1966), closing the plaza on the west: the front of five arches,
  the flat roof behind it, the stage house rising from the roof, a lower annex on the south side at the back;
- David Geffen Hall (Max Abramovitz, 1962; rebuilt inside 2022), on the north side, drawn exactly as in
  new-york-philharmonic.py (the same frame, outline and parts, copied here so that the two drawings match);
- the David H. Koch Theater (Philip Johnson, 1964), on the south side: a loggia of paired piers on the plaza front,
  a balcony across it, a solid end to Columbus Avenue, the raised auditorium roof and the stage house at the back;
- the Vivian Beaumont Theater and the New York Public Library for the Performing Arts (Eero Saarinen with Skidmore,
  Owings & Merrill, 1965), north of the Met and joined to it at the back: the plaza-level glass wall under the heavy
  travertine attic that holds the library stacks, and on the roof the Claire Tow Theater (H3, 2012).
Left out: Juilliard and Alice Tully Hall across 65th Street, Damrosch Park and its bandshell, the Lincoln restaurant
pavilion with its lawn roof on Hearst Plaza (a separate low building), and the plazas themselves.

Sources: OpenStreetMap's outlines (Metropolitan Opera House, way 265354534; David H. Koch Theater, 265354528; the
Beaumont and library, 269223978; David Geffen Hall, 265354527) and its parts; Wikimedia Commons photographs: two views
west from a tower on Columbus Avenue ("20141009 Metropolitan Opera House NYC.jpg", "20141009 Views of Metropolitan
Opera House from buildings.jpg"), the plaza front of the Met ("Lincoln Center Overview (48047495362).jpg",
"Lincoln Centre (6213938595).jpg"), the Koch and the Met from Columbus Avenue, the Met's south side, and the Beaumont
from Hearst Plaza and from 65th Street. Published: the Met's arch shells, 96 ft (29.3 m) above the plaza; its fly loft,
110 ft above the stage; the Beaumont's attic trusses, 20 ft high and 153 ft long. OpenStreetMap's heights are kept for
the Koch (24, 27 and 31.7 m), the Beaumont (attic 22 m, Claire Tow 28.2 m) and the Met's south annex and the link to
the Beaumont (19 m). Estimated from the photographs and those figures: the Met's front and roof at 30.5 m (its
OpenStreetMap height of 25 m is too low for 29.3 m arches), its stage house at 40 m, the arches' spring at 22.6 m
and crown at 28 m on piers 1.6 m wide, the glass 4.3 m behind the arch piers; the Koch's loggia 4 m deep, seven pairs of piers and the
balcony at 8.5 m; the Beaumont's glass wall set 6 m back under the attic on the plaza side and 4 m on 65th Street,
over a podium of 5 m on the 65th Street side.

`along` runs Manhattan north (bearing 29), up the avenues; `out` runs Manhattan east, towards Columbus Avenue. The
origin is the Lincoln Center record's pin, inside the Met just behind its front (the front is at out = 15.3); the
Koch fills along = -92 to -12.5, Geffen along = 39 to 118, both at out = 42.5 to 102; the Beaumont runs from
along = 58 to 65th Street at along = 119.
"""

LAT, LON = 40.772518, -73.984218   # the Lincoln Center pin: the frame does not move with the record that reuses it


def geffen(h, p):
    """David Geffen Hall, as new-york-philharmonic.py draws it; returns its outline ring."""
    s = h.site(29, 40.772639, -73.983552)
    part = h.part
    L, W = 79.2, 59.4
    cornice = 22.4
    p.append(part(s.box(4.5, L - 4.5, 4.5, W - 4.5), 0, 5.8))
    p.append(part(s.box(2.5, L - 2.5, 2.5, W - 2.5), 5.8, cornice))
    p.append(part(s.box(0.6, L - 0.6, 0.6, W - 0.6), 5.8, 6.6))
    cw, cd = 1.5, 1.2
    cols = set()
    for i in range(10):
        o = i * W / 9
        cols.add((0.0, round(o, 2)))
        cols.add((L, round(o, 2)))
    for i in range(14):
        a = i * L / 13
        cols.add((round(a, 2), 0.0))
        cols.add((round(a, 2), W))
    for a, o in sorted(cols):
        a0 = min(max(a - cw / 2, 0), L - cw) if o in (0.0, W) and a not in (0.0, L) else (0 if a == 0 else L - cd)
        a1 = a0 + (cw if o in (0.0, W) and a not in (0.0, L) else cd)
        o0 = min(max(o - cw / 2, 0), W - cw) if a in (0.0, L) else (0 if o == 0 else W - cd)
        o1 = o0 + (cw if a in (0.0, L) else cd)
        p.append(part(s.box(a0, a1, o0, o1), 0, cornice))
    p.append(part(s.box(0, L, 0, W), cornice, 24.0))
    hall = [(19.6, 46.4), (18.8, 39.1), (18.4, 29.8), (18.8, 20.7), (20.1, 12.5), (27.5, 10.6), (42.0, 9.0), (57.7, 9.9),
            (73.2, 11.6), (73.2, 47.5), (58.9, 49.2), (44.6, 49.9), (29.5, 48.6)]
    p.append(part(s.ring(hall), 24.0, 27.4))
    return [[-73.982934, 40.772383], [-73.983552, 40.772639], [-73.983097, 40.773261], [-73.982481, 40.773002],
            [-73.982934, 40.772383]]


def met(s, part, p):
    """The Metropolitan Opera House."""
    front, glass = 15.3, 11.0
    a_s, a_n = -13.0, 39.3          # the south and north corners of the front
    roof = 30.5
    # The house behind the arches: the mapped outline, cut back to the glass line at the front.
    body = [(a_n, glass), (a_s, glass), (-12.7, -61.3), (-12.7, -112.8), (-13.5, -121.6), (39.7, -122.0), (39.7, -62.4),
            (39.1, 8.6)]
    p.append(part(s.ring(body), 0, roof))
    # The lower annex at the back of the south side.
    p.append(part(s.box(-21.9, -12.7, -112.5, -61.3), 0, 19.0))
    # The stage house, rising from the roof towards the back.
    p.append(part(s.box(-3.5, 29.6, -103.7, -60.3), roof, 40.0))
    # The front: six slender piers carrying five arches under a band at the top.
    bay = (a_n - a_s) / 5
    pier = 1.6
    spring, crown, r = 22.6, 28.0, (bay - pier) / 2
    for i in range(6):
        a = a_s + i * bay
        a0 = min(max(a - pier / 2, a_s), a_n - pier)
        p.append(part(s.box(a0, a0 + pier, glass, front), 0, crown))
    p.append(part(s.box(a_s, a_n, glass, front), crown, roof))
    # The arch heads, stepped: at each pier, blocks reaching into the bays on either side, each step higher and
    # reaching less far (the arch is a little taller than a half circle: rise 5.4 m on a span of 8.9 m).
    for i in range(6):
        a = a_s + i * bay
        for d in (4.1, 3.5, 2.6):
            base = spring + (crown - spring) * (1 - (d / r) ** 2) ** 0.5
            # d is measured from the middle of the bay, so the block runs from d past one bay's middle to d short
            # of the next one's.
            x0, x1 = max(a - bay / 2 + d, a_s), min(a + bay / 2 - d, a_n)
            p.append(part(s.box(x0, x1, glass, front), round(base, 2), crown))


def koch(s, part, p):
    """The David H. Koch Theater."""
    a_s, a_n = -92.0, -12.5          # the back (62nd Street side) and the plaza front
    o_w, o_e = 42.8, 102.0
    cornice = 22.5
    deep = 4.0                        # the loggia behind the piers
    end = 97.0                        # the solid end to Columbus Avenue
    p.append(part(s.box(a_s, a_n - deep, o_w, o_e), 0, cornice))
    p.append(part(s.box(a_n - deep, a_n, end, o_e), 0, cornice))
    # The balcony across the loggia.
    p.append(part(s.box(a_n - deep, a_n - 1.2, o_w, end), 8.5, 9.6))
    # Seven pairs of piers along the plaza front.
    pw, gap = 1.2, 0.8
    span = end - o_w
    for i in range(7):
        c = o_w + 1.2 + i * (span - 2.4) / 6
        for o0 in (c - gap / 2 - pw, c + gap / 2):
            o0 = min(max(o0, o_w), end - pw)
            p.append(part(s.box(a_n - 1.5, a_n, o0, o0 + pw), 0, cornice))
    p.append(part(s.box(a_s, a_n, o_w, o_e), cornice, 24.0))
    # The auditorium roof and the stage house, as OpenStreetMap maps them.
    p.append(part(s.box(-85.5, -26.8, 50.6, 92.8), 24.0, 27.0))
    p.append(part(s.box(-89.2, -71.9, 59.4, 84.5), 24.0, 31.7))


def beaumont(s, part, p):
    """The Vivian Beaumont Theater and the library, with the Claire Tow Theater on the roof."""
    a_s, a_n = 58.1, 119.0
    o_w, o_e = -122.0, -30.0
    # The link to the Met at the back.
    p.append(part(s.box(39.7, a_s, o_w, -62.5), 0, 19.0))
    # The backstage block, solid to the top.
    p.append(part(s.box(a_s, a_n, o_w, -62.5), 0, 22.0))
    # The podium on the 65th Street side, then the glass wall set back under the attic.
    p.append(part(s.box(a_s, a_n, -62.5, o_e), 0, 5.0))
    p.append(part(s.box(a_s, a_n - 4.0, -62.5, o_e - 6.0), 5.0, 14.0))
    for a in (a_s + 4.0, a_n - 10.0):
        p.append(part(s.box(a, a + 1.6, o_e - 6.0, o_e - 4.4), 5.0, 14.0))
    p.append(part(s.box(a_s, a_n, -62.5, o_e), 14.0, 22.0))
    # The Claire Tow Theater.
    tow = [(67.6, -102.6), (109.8, -102.7), (109.9, -71.8), (114.8, -71.8), (114.8, -49.5), (64.0, -49.5),
           (64.0, -79.0), (67.7, -79.0)]
    p.append(part(s.ring(tow), 22.0, 28.2))


def draw(h):
    s = h.site(29, LAT, LON)
    part = h.part
    p = []
    met(s, part, p)
    beaumont(s, part, p)
    koch(s, part, p)
    hall = geffen(h, p)
    # The Met and the Beaumont stand on one outline, joined at the back.
    west = s.ring([(39.3, 15.3), (-13.0, 15.1), (-12.7, -61.3), (-21.7, -61.3), (-21.9, -112.5), (-13.3, -112.8),
                   (-13.5, -121.6), (39.7, -122.0), (119.5, -122.0), (118.8, -47.1), (119.1, -30.4), (58.2, -30.0),
                   (58.1, -62.5), (39.7, -62.4), (39.1, 8.6)])
    south = s.ring([(-92.1, 102.0), (-92.0, 42.8), (-12.5, 42.7), (-12.5, 101.9)])
    # The mark: the Met's front, five tall arches under the band at the top.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Columbus Avenue across the plaza: the camera looks Manhattan west at the Met, the Koch on the left and
    # Geffen Hall on the right.
    return {'o': [west, south, hall], 'p': p, 'v': 299, 'g': mark}
