"""MIT Media Lab, Cambridge, Massachusetts: the Media Lab complex, Fumihiko Maki's building E14, 75 Amherst Street
(Maki and Associates with Leers Weinzapfel, opened March 2010), joined on its north side to I.M. Pei's Wiesner Building
E15, 20 Ames Street (I.M. Pei & Partners, 1985), which the Lab shares with the List Visual Arts Center.

The record is an organisation, but one with buildings of its own: E15 was built for the Lab and E14 was built as its
extension, so both are drawn. No other space in the atlas holds either building.

Sources: OpenStreetMap ways 177921761 (E14, 7 levels, 32.5 m) and 177921762 (E15) with E15's parts (main block
19 m, atrium lantern 19 to 22 m, the open north corners, the concrete portal on the plaza); Esri World Imagery at
zoom 19 for E14's roof (the cantilevered top roof with its rounded south-west corner and glazed atrium skylight, the
drum at the south-east, the raised block at the north-east, the penthouse and plant yard by E15); Wikimedia Commons
"MIT Building E14.jpg" (from the corner of Amherst Street, looking north-west), "MIT Media Lab new building.jpg" (the
Amherst and Ames corner) and "Wiesner Building, MIT, Cambridge MA.jpg" (E15 from the plaza with the portal).

Published: E14 is six storeys (MIT News, 2010); the plan positions come from the mapped outlines. Estimated from the
photographs: E14's screened body to 24 m (five storeys of double-height labs and offices), the recessed glazed top
floor to 29.5 m under a 1.5 m roof slab, the drum to 35 m, the north-east block to 32 m, the penthouse to 32 m;
E15's heights are OpenStreetMap's, the portal beam's depth (12.5 to 14 m) is estimated.

`along` runs east-north-east (bearing 66) along Amherst Street; `out` runs south-south-east, towards Amherst Street.
The origin is the record's pin, on the middle of E15; Ames Street is at along = -19, E15 spans out = -28 to 22, E14
out = 22 to 68.
"""
import math


def draw(h):
    s = h.site(66, 42.3608, -71.08768)
    part = h.part
    p = []
    # E15, the Wiesner Building (as OpenStreetMap maps it): the main block, the corners open below on the plaza side,
    # their corner columns, the atrium lantern and the band beside it.
    p.append(part(s.ring([(-19.0, -19.8), (-0.6, -19.8), (-0.7, -28.2), (24.2, -28.1), (23.9, -8.5), (30.9, -8.4),
                          (30.6, 22.3), (-19.2, 22.0)]), 0, 19.0))
    p.append(part(s.box(24.0, 31.0, -28.0, -8.5), 9.0, 19.0))
    p.append(part(s.box(-18.9, -0.7, -28.2, -19.8), 5.5, 19.0))
    p.append(part(s.circle(-18.6, -27.9, 0.4, 8), 0, 5.5))
    p.append(part(s.circle(30.7, -27.7, 0.4, 8), 0, 9.0))
    p.append(part(s.box(-9.3, 11.6, -8.0, 15.8), 19.0, 22.0))
    p.append(part(s.box(-9.3, 11.4, -17.8, -8.0), 19.0, 20.5))
    # The concrete portal on the plaza north of E15: one column and a beam back to the building.
    p.append(part(s.circle(-5.1, -46.8, 0.8, 12), 0, 12.5))
    p.append(part(s.box(-5.5, -0.8, -50.0, -28.2), 12.5, 14.0))
    # E14, Maki's building: the screened body, five storeys, on the whole mapped outline.
    e14 = s.ring([(-18.8, 22.2), (29.1, 22.2), (29.1, 25.0), (40.0, 25.0), (40.0, 29.1), (43.0, 29.1), (43.0, 47.9),
                  (41.3, 47.9), (41.3, 67.9), (-18.7, 68.0)])
    p.append(part(e14, 0, 24.0))
    # The raised block at the north-east corner, glazed in its top two floors.
    p.append(part(s.ring([(22.0, 25.0), (40.0, 25.0), (40.0, 29.1), (43.0, 29.1), (43.0, 47.9), (22.0, 47.9)]), 24.0, 32.0))
    # The recessed glazed top floor and the cantilevered roof over it, rounded at the south-west corner.
    def top(inset):
        r = 6.0 - inset
        pts = [(-16.5 + inset, 36.0 + inset), (22.0, 36.0 + inset), (22.0, 48.0 + inset), (41.3 - inset, 48.0 + inset),
               (41.3 - inset, 67.8 - inset)]
        cx, co = -16.5 + inset + r, 67.8 - inset - r
        for i in range(7):
            t = math.radians(90 + 90 * i / 6)
            pts.append((cx + r * math.cos(t), co + r * math.sin(t)))
        return s.ring(pts)
    p.append(part(top(2.0), 24.0, 29.5))
    p.append(part(top(0.0), 29.5, 31.0))
    # The glazed atrium skylight on the roof.
    p.append(part(s.box(1.0, 15.0, 41.5, 57.5), 31.0, 31.8))
    # The drum at the south-east corner.
    p.append(part(s.circle(30.0, 56.0, 7.0, 32), 31.0, 35.0))
    # The penthouse between E15 and the top roof, and the plant yard beside it.
    p.append(part(s.box(4.0, 21.0, 22.5, 36.0), 24.0, 32.0))
    p.append(part(s.box(-12.0, 2.0, 26.0, 34.0), 24.0, 27.0))
    outline = s.ring([(-18.9, -28.3), (31.0, -28.0), (30.7, 22.3), (29.1, 22.3), (29.1, 25.0), (40.0, 25.0),
                      (40.0, 29.1), (43.0, 29.1), (43.0, 47.9), (41.3, 47.9), (41.3, 67.9), (-18.7, 68.0),
                      (-18.8, 25.7), (-19.2, 22.0)])
    return {
        'o': [outline],
        'p': p,
        'v': 330,
        'g': [
            '.......###.',
            '.......###.',
            '###########',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.###...###.',
        ],
    }
