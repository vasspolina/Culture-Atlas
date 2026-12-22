"""Koorie Heritage Trust, Federation Square, Melbourne: the Birrarung Building, formerly the Yarra Building (Lab
Architecture Studio with Bates Smart, 1997 to 2002; the Trust's interiors by Lyons with Greenaway Architects, 2015 and
2023 to 2024).

The record is an organisation. It is drawn at the building it occupies: since its 2024 expansion the Trust fills all
three levels of the Birrarung Building on the south side of the square, between the plaza and the river. OpenStreetMap
way 22963268 (name Birrarung Building, old_name Yarra Building) outlines it, and the Trust's own node (levels 1 to 3)
lies inside it. No other drawing in tools/by_hand covers it: acmi.py draws the Alfred Deakin Building on the north
side of the square, which this one does not touch.

Sources: the OSM outline (kept as mapped; about 45 m by 30 m, which agrees with the Trust's floor areas of about
1,000 m2 a level given by Lyons); Wikimedia Commons photographs "Koorie Heritage Trust - Yarra Building, Fed Square.jpg"
(the glazed entrance on the plaza under the steel frame and the triangulated glass and zinc panels),
"Fed Square, Melbourne, west view 20230219_1.jpg" (the plaza front, with a box rising over the east end of the roof)
and "Fed Square from Eureka Skydeck.jpg" (the aerial view from the south-west: flat roofs, the box on top, trees to the
east); Lyons's interior photographs (the upper floors glazed behind the steel frame, looking out to the square).
Published: the outline (OSM) and the three levels (Lyons, the Trust). Estimated from the photographs: about 14 m to
the roof over the plaza (three tall levels; a little lower than the 19 m Alfred Deakin blocks across the square),
the roof box about 4 m higher, and a glazed ground floor set about 2 m back under the overhanging panels.
`along` runs east-north-east with the plaza front (from -24 to 21); `out` runs south-south-east from the plaza front
(out = -12) toward the river (out = 19).
"""


def draw(h):
    s = h.site(70, -37.81822, 144.96922)
    part = h.part
    outline = [[144.969474, -37.818327], [144.969397, -37.818348], [144.969206, -37.818346], [144.969196, -37.818323],
               [144.969096, -37.818353], [144.969003, -37.818381], [144.968982, -37.818302], [144.968969, -37.818251],
               [144.968964, -37.818229], [144.968963, -37.818178], [144.969032, -37.818158], [144.969048, -37.818154],
               [144.969056, -37.818152], [144.969088, -37.818141], [144.969139, -37.818122], [144.969234, -37.818112],
               [144.969291, -37.818086], [144.969333, -37.81814], [144.969345, -37.818157], [144.969405, -37.818163],
               [144.969452, -37.818167], [144.969481, -37.818235], [144.969473, -37.81824], [144.969474, -37.818327]]
    pts = [s.of(p) for p in outline[:-1]]
    # The ground floor, glazed, standing back about 2 m from the plaza front under the panels above.
    ground = s.ring([(a, max(o, -10.0)) if o < -10.0 else (a, o) for a, o in pts])
    p = [part(ground, 0, 4.5),
         part(outline, 4.5, 14.0),
         # The box over the east end of the roof.
         part(s.box(0, 12, -9, 3), 14.0, 18.0)]
    # Its mark: the faceted front of triangles over the glazed ground floor, the box on top over its east end (to the left).
    mark = ['.####......',
            '.####......',
            '###########',
            '#.##.#.##.#',
            '##..###..##',
            '#.##.#.##.#',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the plaza, looking south-south-east at the front.
    return {'o': [outline], 'p': p, 'v': 160, 'g': mark}
