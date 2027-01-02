"""cubus kunsthalle, Friedrich-Wilhelm-Strasse 64, in the Kantpark in Duisburg: the former Niederrheinisches Museum, a low
glazed hall with a taller two-storey hall set across it, and the low wing of the cafe that the kunsthalle sublets.

Sources: North Rhine-Westphalia's LoD2 building model (DENW21AL1000Cp0j, one building in seven blocks) for the walls; the
state's 0.5 m surface model for the heights; photographs in the record's folder (sources.txt) of the entrance front, the
court, the red doorway in the end of the tall hall and the park side. OpenStreetMap (ways 38967645 and 38967644) stops the
glazed hall 7 m short on the north and the tall hall 8 m short on the south; the photographs of the entrance front fit the
state's model, which is followed. The kunsthalle's own site says it took over the whole building and sublets the cafe.

Measured, metres above the paving (32.7 m above sea): tall hall 6.8 at its faint ridge and 6.3 at the edges, glazed hall 3.6,
link 3.8 and 3.1, cafe wing 3.7. Trees hide the far ends of the tall hall and of the cafe wing from the air: their
length is the state model's.

Left out: the billboard, the glazed porch of the cafe, garden sheds, and the steps of the terrace.

`along` runs east-south-east (bearing 105) towards the street; `out` runs south-south-west into the park.
"""


def draw(h):
    s = h.site(105, 51.43, 6.76833)
    glazed = [(-13.4, -27.4), (14.9, -27.0), (14.5, -5.5), (1.4, -5.8), (1.4, -6.8), (-13.4, -6.9)]
    link = [(-25.8, -15.6), (-19, -15.6), (-19, -7.1), (-25.8, -7.1)]
    cafe = [(-27.3, -46.2), (-26.7, -33.1), (-26.5, -28.5), (-25.8, -15.6), (-25.4, -3.0), (-36.0, -2.6), (-38.0, -45.8)]
    parts = [
        h.part(s.ring(glazed), 0, 3.6),
        h.part(s.box(-19.0, -10.9, -17.7, 20.2), 0, 6.8, .5, 'hipped'),
        h.part(s.ring(cafe), 0, 3.7),
    ]
    for edge in (-15.6, -7.1):
        q = s.slope([(-25.8, edge), (-19, edge)], [(-25.8, -11.35), (-19, -11.35)], 3.1, 3.8)
        q[1] = 0
        parts.append(q)
    return {'o': [s.ring(glazed), s.box(-19.0, -10.9, -17.7, 20.2), s.ring(link), s.ring(cafe)], 'p': parts, 'v': 165,
            'g': ['.......####', '.......#..#', '########..#', '#.#.#.##..#', '#.#.#.##..#', '###########']}
