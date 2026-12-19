"""Southern Exposure (SoEx), 3030 20th Street at Alabama Street, Mission District (an early-20th-century brick
warehouse, once a sausage factory; refitted as SoEx's gallery, opened October 2009).

The building houses the organisation, so it is drawn. Sources: OpenStreetMap's footprint (way 260946376, tagged
3030 20th Street, with the Southern Exposure node inside it), the photograph from the corner of 20th and Alabama on
Wikimedia Commons ("Southern Exposure building.jpg", 2015), and SoEx's own description of a 4,000 square foot space
with high ceilings and roll-up garage doors (Mission Local, soex.org). One storey behind a flat parapet; the
20th Street side has a row of tall arched window bays, the Alabama Street side a long steel canopy over glazed
garage doors and the entrance. Published: the footprint (15.5 m on 20th Street, 29 m on Alabama, the north part of
the Alabama wall set back 2.6 m). Estimated from the photograph against its doors: the parapet at 7.5 m, the roof
behind it at 6.9 m, the canopy at about 4.6 to 4.9 m, projecting 2.6 m. Where the canopy ends to the north is not in
the photograph; it is drawn over the southern 13 m. `along` runs north up Alabama Street from the corner with 20th
Street; `out` runs east along 20th Street, away from Alabama. The east wall is shared with the neighbours.
"""


def draw(h):
    # The southwest corner, at 20th and Alabama; the Alabama wall runs at a bearing of 356.
    s = h.site(356.03, 37.7591812, -122.4115327)
    part = h.part
    roof, top, t = 6.9, 7.5, 0.4
    p = []
    # The hall: the southern part, flush with Alabama Street, and the northern part, set back 2.6 m.
    p.append(part(s.box(0, 13.3, 0, 15.5), 0, roof))
    p.append(part(s.box(13.3, 29.0, 2.6, 15.5), 0, roof))
    # The parapet round the flat roof.
    for a0, a1, o0, o1 in ((0, t, 0, 15.5), (0, 13.3, 0, t), (13.3 - t, 13.3, 0, 2.6 + t), (13.3, 29.0, 2.6, 2.6 + t),
                           (29.0 - t, 29.0, 2.6, 15.5), (0, 29.0, 15.5 - t, 15.5)):
        p.append(part(s.box(a0, a1, o0, o1), roof, top))
    # The steel canopy over the Alabama Street doors.
    p.append(part(s.box(0.6, 13.3, -2.6, 0), 4.6, 4.9))
    o = s.ring([(29.0, 2.6), (29.0, 15.5), (0, 15.5), (0, 0), (13.3, 0), (13.3, 2.6)])
    # Its mark: the Alabama Street front as seen from the corner, the canopy over the glazed doors.
    mark = ['.##########',
            '.##########',
            '########.##',
            '.#..#..#.##',
            '.#..#..#.##',
            '.#..#..#.##',
            '.##########']
    # Seen from the corner of 20th and Alabama, as in the photograph: the camera looks northeast at the corner.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
