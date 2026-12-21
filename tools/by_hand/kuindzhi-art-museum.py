"""Kuindzhi Art Museum, Heorhiivska Street 58, Mariupol (an Art Nouveau mansion of 1902, said to be a wedding gift
in the Heotsyntov / Hiatsyntov family; architect not established; museum opened in the house in 2010).

Drawn as it stood before March 2022. A Russian airstrike hit it on 21 March 2022, during the siege of Mariupol. The
Art Newspaper (5 August 2024) counts it with the main building as the most severely damaged of the city museum's
three branches. Its photograph from April 2022 shows a gallery room with a wall broken through and the ceiling down.
The house's walls were still standing then. The searches done for this file (December 2026) found no report that the
house has been repaired or reopened under the occupation. Its present state is not known from any source seen here.

Sources: OpenStreetMap way 334316574 (Heorhiivska 58, 2 levels, height 10, pyramidal roof), with the museum's node
4732439270 inside it. The outline is taken from that way unchanged: it is square to the street, 17.5 m along it.
Photograph seen: the street front from Heorhiivska Street, in The Art Newspaper of 23 March 2022 (captioned "Kuindzhi
Art Museum"). It shows two tall storeys behind a fence and a garden. A central bay holds the entrance, an arched loggia
and a curved attic gable with a half-round window, and it rises above the eaves. To its right (west) is a narrow
stair bay with a tall arched window. Hipped roofs stand on either side. A 2016 drawing on Commons ("345 Gravity my
Mariupol 2016 03") shows the same front. Published: two storeys and a 10 m height (OpenStreetMap tags). Estimated from
the photograph, scaled to the 17.5 m front: the 10 m eaves, the roofs, and the central bay to 14.5 m at its crown. The
widths of the bays and the west wing's lower roof are estimates too. The rear was not seen: the narrow strip at the back of
the mapped outline is drawn as a flat-roofed block at the eaves height of 10 m. The central bay stands 0.4 m proud of
the mapped front, as it does in the photograph.

Frame: h.site(98) at the mapped north-west corner: `along` runs east-south-east along the street front, `out` runs
south, into the plot, in metres.
"""

LAT, LON = 47.0935629, 37.5507347


def draw(h):
    s = h.site(98, LAT, LON)
    part = h.part
    outline = s.ring([(0, 0), (0, 1.8), (-3.3, 1.8), (-3.3, 13.6), (-0.4, 13.7), (-0.4, 15.2), (8.2, 15.3),
                      (8.2, 16.6), (17.5, 16.7), (17.5, 0.1)])
    p = [
        # The main house: two tall storeys under a hipped roof.
        part(s.box(0, 17.5, 0, 15.2), 0, 12.8, 2.8, 'hipped'),
        # The strip at the back of the outline, under a flat roof.
        part(s.box(8.2, 17.5, 15.2, 16.7), 0, 10),
        # The west wing, set back 1.8 m, a little lower.
        part(s.box(-3.3, 0, 1.8, 13.6), 0, 12.3, 2.8, 'hipped'),
        # The central bay: entrance and arched loggia, rising above the eaves.
        part(s.box(7.5, 12.1, -0.4, 5.0), 0, 13.0),
        # Its curved attic gable with the half-round window.
        part(s.box(8.2, 11.4, -0.4, 0.8), 13.0, 14.5, 1.5, 'round'),
        # The corner piers either side of the gable.
        part(s.box(7.5, 8.2, -0.4, 0.8), 13.0, 13.8),
        part(s.box(11.4, 12.1, -0.4, 0.8), 13.0, 13.8),
        # The stair bay with the tall arched window, its head above the eaves.
        part(s.box(4.6, 6.9, -0.2, 3.0), 0, 11.4, 1.2, 'round'),
    ]
    # Its mark: the front, with the curved gable over the central bay and hipped roofs either side.
    mark = ['....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '###########',
            '##.##.##.##',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # The front faces north onto Heorhiivska Street: the camera looks south.
    return {'o': [outline], 'p': p, 'v': 188, 'g': mark}
