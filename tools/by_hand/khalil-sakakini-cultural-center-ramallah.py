"""Khalil Sakakini Cultural Centre, 4 Al-Raja Street, Ramallah (a stone family house of the early 20th century, the
home of Khalil Salem Salah, mayor of Ramallah; owned by the Palestinian Ministry of Culture, restored for the centre,
which opened there in 1996).

Al-Raja (Hope) Street is named for the Lutheran Church of Hope and its school, which stand beside the house. The record's
pin (31.9025, 35.2012) lies about 420 m north of the house, in Al-Masyoun. OpenStreetMap's museum node 4483793070
"Sakakini Cultural Center" and the Wikipedia coordinates (31.89863, 35.20179) both put it on Al-Raja Street, and the
house is drawn there.

Sources: OpenStreetMap way 1490447641 (a Microsoft footprint, no name, no height), which matches the red-tiled hipped
roof and the flat-roofed corner beside it on the Esri World Imagery aerial. The way tagged "al sakakeeni" (933633097)
lies on the street, not on the house, and is not used. Photographs seen: the centre's own sakakini.org about-page
pictures (the street front with the arched gate, No. 4, the boundary wall and the house above it; the same front at
night; the garden behind). They show a dressed-stone house over a raised base: a main block of two tall storeys with
arched windows under a hipped tiled roof with a glazed gabled attic dormer, a two-storey flat-roofed wing with a roof
terrace at its street corner, and a balcony on two square pillars at first-floor level in front of the wing.
Published: nothing but the address, the date (early 20th century) and the names of its spaces (garden, attic,
balcony). Estimated: every height (raised base 1.2 m, storeys of about 4.2 m, eaves at 9.6 m, roof 3.8 m, dormer and
balcony sizes), from the photographs. The split between main block and wing is taken from the aerial.

Frame: h.site(66) at the OpenStreetMap museum node: `along` runs east-north-east with the street front, `out` runs
south-south-east into the plot, in metres. The street front is at out = -3.3.
"""

LAT, LON = 31.8987247, 35.2017526


def draw(h):
    s = h.site(66, LAT, LON)
    part = h.part
    p = []
    # The outline: OpenStreetMap way 1490447641, in this frame.
    outline = s.ring([(-4.5, 9.4), (-4.5, 5.1), (-3.1, 5.1), (-3.0, -3.3), (-19.6, -3.4), (-19.7, 12.6),
                      (-9.2, 12.7), (-9.2, 9.4)])
    # Main block: two storeys over a raised base under a hipped tiled roof.
    p.append(part(s.box(-19.6, -7.4, -3.3, 12.6), 0, 13.4, 3.8, 'hipped'))
    # The glazed attic dormer on the street slope of the roof.
    p.append(part(s.box(-15.2, -11.8, -0.6, 3.6), 9.6, 13.6, 1.4, 'gabled'))
    # Flat-roofed wing at the street corner (roof terrace), with its back step.
    p.append(part(s.box(-7.4, -3.0, -3.3, 5.1), 0, 9.2))
    p.append(part(s.box(-7.4, -4.5, 5.1, 9.4), 0, 9.2))
    p.append(part(s.box(-9.2, -7.4, 9.4, 12.6), 0, 6.0))
    # Balcony at first-floor level in front of the wing, on two square pillars.
    p.append(part(s.box(-9.8, -3.6, -5.6, -3.3), 5.2, 5.6))
    p.append(part(s.box(-9.6, -9.1, -5.5, -5.0), 0, 5.2))
    p.append(part(s.box(-4.3, -3.8, -5.5, -5.0), 0, 5.2))
    # Its mark: the hipped roof and dormer of the main block, the lower flat wing beside it.
    mark = ['......##...',
            '......##...',
            '....######.',
            '...########',
            '###.######.',
            '###.######.',
            '###.#.#..#.',
            '###########',
            '###########']
    # Looking south-south-east from Al-Raja Street at the front: the flat wing on the left, as in the photographs.
    return {'o': [outline], 'p': p, 'v': 160, 'g': mark}
