"""Museum of Modern Egyptian Art, Cairo Opera House grounds, Gezira (the former exhibition grounds of Zamalek; the
building became the collection's home in 1983 and opened as the museum in 1991).

A flat-roofed, stone-coloured block of two tall storeys, about 64 by 37 m, its long fronts facing north and south.
The entrance front faces south, onto the paved plaza between the museum and the opera house: a central entrance block
with three tall pointed-arch windows over a pillared porch, set between four pylons that rise above the parapet;
squat round towers with stepped caps stand at its two corners; lower ranges run out to either side. Behind them the
main block stands higher, with a raised flat-roofed hall over the middle; on the north side a projecting bay with three
arched windows faces Cairo Tower.

Which building. The record's pin (and Wikidata's coordinate) falls on the narrow office slab west of the opera house
(OpenStreetMap way 97229402, 23 by 85 m), which is also tagged with the museum's name. The museum is the building
north-east of the opera, OpenStreetMap way 213181178, whose mapper notes having photographed its entrance. The
Wikimedia Commons photograph "Cairo ModernArts byDanielCsorfoly.JPG" shows the entrance front with the name over the
door ("Museum of Egyptian Modern Art") and Cairo Tower behind it, which fits this building's south front and not the
slab, whose long sides face east and west. "A shot taken from Cairo Tower that includes the Cairo Opera, Museum of
Egyptian Modern Arts and the Nile.jpg" shows it from the north: the arched north bay, the raised middle hall, the
pylon tops along the far (south) edge facing the plaza with its fountain, the round double pavilion to its east.

Sources and figures. The outline is way 213181178 as mapped; it fits Esri World Imagery (zoom 19), which also gives
the raised middle hall, the low annex at the north-east corner, the entrance block projecting about 4 m beyond the
mapped south face and one of the corner towers. No published dimensions or heights were found: every height is
estimated from the entrance photograph (a person at the door for scale): front ranges 11 m, main block 14 m,
entrance block 16.5 m, pylons to 19 m, corner towers about 13.5 m, middle hall 18 m. The pylon spacing (about 5.3 m)
and the towers' width (about 4.8 m) are measured from the same photograph.

`along` runs east along the south front (bearing 88.3) from the mapped south-west corner; `out` runs south, so the
mapped south face is out = 0 and the building lies at negative out.
"""


def draw(h):
    s = h.site(88.3, 30.0435113, 31.2243942)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # The main block behind the south ranges, its north face stepping as mapped, and the arched bay on the north.
    block(0.0, 15.0, -35.5, -6.0, 14.0)
    block(15.0, 49.5, -36.9, -6.0, 14.0)
    block(49.5, 64.0, -36.9, -6.0, 14.0)
    block(15.0, 49.5, -43.9, -36.9, 13.0)
    # The raised hall over the middle.
    block(24.5, 42.0, -30.0, -13.5, 18.0, 14.0)
    # The low annex at the north-east corner.
    block(64.0, 69.5, -39.0, -26.0, 7.0)

    # The south ranges to either side of the entrance, lower than the main block.
    block(0.0, 19.0, -6.0, 0.0, 11.0)
    block(50.0, 64.0, -6.0, 0.0, 11.0)

    # The entrance block, its arched middle standing forward, the four pylons rising above it.
    block(19.0, 50.0, -6.0, 2.5, 15.0)
    block(26.0, 43.0, -6.0, 4.0, 16.5)
    for a in (26.55, 31.85, 37.15, 42.45):
        block(a - 0.75, a + 0.75, 3.0, 5.0, 18.2)
        block(a - 0.95, a + 0.95, 2.8, 5.2, 19.0, 18.2)

    # The round corner towers with their stepped caps.
    for a in (17.8, 51.2):
        p.append(part(s.circle(a, 0.8, 2.4, 24), 0, 12.0))
        p.append(part(s.circle(a, 0.8, 2.8, 24), 12.0, 12.6))
        p.append(part(s.circle(a, 0.8, 2.1, 24), 12.6, 13.6))

    # The ground the building covers: the mapped outline, with the entrance block and the annex added.
    o = [s.ring([(0.0, 0.0), (0.0, -35.5), (15.0, -35.5), (15.0, -43.9), (49.5, -43.9), (49.5, -36.9), (64.0, -36.9),
                 (64.0, -39.0), (69.5, -39.0), (69.5, -26.0), (64.0, -26.0), (64.0, 0.0), (53.5, 0.0), (53.5, 3.2),
                 (50.0, 3.2), (50.0, 2.5), (43.0, 2.5), (43.0, 5.0), (26.0, 5.0), (26.0, 2.5), (19.0, 2.5), (19.0, 3.2),
                 (15.5, 3.2), (15.5, 0.0)])]

    # Its mark: the entrance front, four pylons over three arches, the corner towers, the lower ranges, the porch.
    mark = ['..#.#.#.#..',
            '..#######..',
            '.##.#.#.##.',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '#.#######.#',
            '###########',
            '#.##...##.#',
            '###.....###',
            '###########']
    # Seen from the plaza to the south, as in the photograph: the camera looks north, a little west of north.
    return {'o': o, 'p': p, 'v': 355, 'g': mark}
