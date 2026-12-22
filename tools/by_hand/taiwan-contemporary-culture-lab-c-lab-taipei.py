"""Taiwan Contemporary Culture Lab (C-LAB), the former Air Force Command Headquarters, 177 Jianguo South Road
Section 1, Taipei: its main building, the old office building (空軍總司令部舊辦公大樓) with the war-room building
(戰情大樓) set against the middle of its south front.

The compound holds many buildings; the pin stands on the old office building, built as the Governor-General's
Industrial Research Institute (completed 1940 to 1943), taken over by the Air Force Command in 1950, the Air Force left
in 2012, C-LAB opened in 2018 and both buildings were designated national monuments in 2024. Their restoration was
finished in July 2026, when the scaffolding came down. The office building is a U: a long two-storey bar of brick
facing south, 140 m long, with two wings running north at its ends, all under hipped roofs of red tiles (the press
calls it the longest timber roof of the Japanese period). On the middle of the south front, facing the parade ground
toward Ren'ai Road, stands the war-room building: a flat-roofed two-storey block of red wall in a white frame, with a
glazed middle bay over the entrance and the Air Force badge on its parapet. That front is how the compound is known.

Sources: OpenStreetMap way 350932858 "行政大樓" (historic=building), the U, and way 350932870 "戰情大樓", the front
block; both match the Esri World Imagery aerial, which shows the hipped red-tile roofs over the bar and wings and the
flat white roof of the front block. Photographs seen: the war-room front from the parade ground and the east wing from
the lawn, in udn.com's report of the restoration (7 July 2026); the press texts give the octagonal bay windows of the
east and west wings and the rooftop catwalk. Published: two storeys (the press names the second floor and the roof
space); the dates. Estimated: every height. Eaves 9.5 m for two laboratory storeys on a plinth, roof 4.5 m on a 21 m
span, ridge 14 m; the front block 11.5 m from the photograph, where it is a little over a third as tall as it is wide.

Frame: h.site(91.9) at the bar's south-west corner: `along` runs east along the south front, `out` runs south;
the court between the wings is at negative `out`.
"""

LAT, LON = 25.0393751, 121.53915

EAVE, RIDGE = 9.5, 14.0


def draw(h):
    s = h.site(91.9, LAT, LON)
    part = h.part
    p = []
    # The U from OpenStreetMap: bar 0..140 along, 0..-20.8 out; wings 21 m wide running to -48.6 / -50.
    u = s.ring([(21.1, -48.6), (0.1, -48.6), (0.0, 0.0), (139.9, 0.0), (140.0, -50.1), (118.9, -50.0),
                (118.8, -20.7), (21.1, -20.8)])
    # Wings: hipped, ridge running north; they carry the bar's hipped ends.
    p.append(part(s.ring([(0.0, 0.0), (21.1, 0.0), (21.1, -48.6), (0.1, -48.6)]), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    p.append(part(s.ring([(118.8, 0.0), (139.9, 0.0), (140.0, -50.1), (118.9, -50.0)]), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    # The bar between them: gabled, ridge along the front, meeting the wings' roofs.
    p.append(part(s.box(21.1, 118.8, -20.8, 0.0), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # A low plinth along the south front.
    p.append(part(s.box(-0.3, 140.3, -0.2, 0.6), 0, 0.8))
    # Small flat stair block on the court side of the bar, in the aerial.
    p.append(part(s.box(52.0, 66.0, -24.5, -20.8), 0, 10.5))
    # The war-room building on the middle of the south front (way 350932870): flat, white frame.
    p.append(part(s.ring([(55.8, 4.0), (56.1, 17.8), (87.2, 17.3), (87.0, 3.5)]), 0, 10.6))
    p.append(part(s.ring([(55.8, 0.0), (55.8, 4.0), (87.0, 3.5), (87.0, 0.0)]), 0, 10.6))
    p.append(part(s.box(55.4, 87.6, -0.3, 18.2), 10.6, 11.5))          # the white parapet frame
    p.append(part(s.box(55.4, 56.6, 17.0, 18.2), 0, 10.6))             # frame posts at the front corners
    p.append(part(s.box(86.4, 87.6, 16.6, 17.8), 0, 10.6))
    p.append(part(s.box(66.0, 77.0, 17.6, 18.6), 4.6, 10.0))          # glazed middle bay, slightly forward
    p.append(part(s.box(62.0, 81.0, 17.6, 21.0), 4.2, 4.8))           # entrance canopy
    p.append(part(s.box(64.0, 79.0, 17.6, 22.5), 0, 0.8))             # entrance steps
    o = [u, s.ring([(55.8, 0.0), (56.1, 17.8), (87.2, 17.3), (87.0, 0.0)])]
    mark = ['...........',
            '..#######..',
            '..#.....#..',
            '.##.###.##.',
            '###.#.#.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks north at the south front and the war-room building.
    return {'o': o, 'p': p, 'v': 2, 'g': mark}
