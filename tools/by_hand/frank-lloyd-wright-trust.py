"""Frank Lloyd Wright Home and Studio, 951 Chicago Avenue / 428 Forest Avenue, Oak Park (Frank Lloyd Wright: home 1889,
playroom and kitchen addition 1895, studio 1898), the Frank Lloyd Wright Trust's headquarters and the building its pin
stands on. The Trust also runs Unity Temple and, in Chicago, the Robie House and the Rookery; no other space's drawing
covers any of them, and this file draws the Home and Studio only.

The footprint is OpenStreetMap's (way 25885716, "Frank Lloyd Wright Home and Studio", wikidata Q3069681), about 31 m
east-west by 23 m north-south, used as it is for the outline and for the positions of the parts. From the English
Wikipedia article: the house faces Forest Avenue to the west, at the south end of the lot; its roof is one large gable
that slopes down to just above the first-floor windows, with two polygonal bays on the west side and a central
chimney; the studio faces Chicago Avenue to the north, its north front about 75 ft (23 m) wide, with a one-storey hall
behind a central entrance loggia, a one-and-a-half-storey octagonal library to the west and a two-storey octagonal
drafting room to the east. From photographs (Wikimedia Commons "FLW_home_and_studio.jpg", the west front;
"Front_View_of_Home.JPG", the studio entrance with the house roof behind; "Frank_Lloyd_Wright_Home_and_Studio_05.JPG",
the loggia columns): the gable about as high as it is wide, the library's brick walls reaching about half the gable's
height. All heights are estimates from those photographs: the house's eaves 3.6 m and ridge 12 m, the rear wing 8.5 m,
the studio hall 4.6 m, the library 6.5 m, the drafting room's square base 5 m and its octagonal upper storey to 9 m under
a low roof to 11 m, the chimneys 13.5 and 12 m.

`along` runs east, `out` runs south, in metres from the north-west corner of the mapped outline.
"""


def draw(h):
    s = h.site(90, 41.8941838, -87.7998302)
    part = h.part

    def box(x0, x1, y0, y1):
        """x east, y north, as measured on the mapped outline."""
        return s.box(x0, x1, -y1, -y0)

    p = []
    # The house: one big gable whose ridge runs east from the Forest Avenue front, eaves low over the first floor.
    p.append(part(box(-1.5, 12.5, -20.0, -8.5), 0, 12.0, 8.4, 'gabled'))
    # The two polygonal bays on the west front, under the roof's edge.
    p.append(part(box(-2.1, -1.5, -18.5, -15.0), 0, 3.4))
    p.append(part(box(-2.1, -1.5, -12.5, -9.5), 0, 3.4))
    # The 1895 addition behind it: kitchen below, the barrel-vaulted playroom above, under a low hipped roof.
    p.append(part(box(12.5, 28.8, -21.5, -10.0), 0, 8.5, 2.5, 'hipped'))
    # The studio along Chicago Avenue: the octagonal library at the west end, on the corner seen from Forest Avenue.
    p.append(part(s.circle(2.1, 4.4, 4.0, 8), 0, 6.5, 1.6, 'pyramidal'))
    # The reception hall behind the entrance loggia, flat-roofed.
    p.append(part(box(6.5, 14.0, -8.5, -0.2), 0, 4.6))
    # The drafting room: a square two-storey base turning octagonal above, with a low roof.
    p.append(part(box(14.0, 24.8, -10.0, -0.2), 0, 5.0))
    p.append(part(s.circle(19.4, 5.1, 5.3, 8), 5.0, 11.0, 2.0, 'pyramidal'))
    # Chimneys: the house's central one and the tall brick stack beside the studio.
    p.append(part(box(5.0, 6.6, -14.6, -13.0), 0, 13.5))
    p.append(part(box(12.6, 14.0, -9.8, -8.4), 0, 12.0))

    outline = [[[-87.7998302, 41.8941838], [-87.7997505, 41.8941877], [-87.7997465, 41.8941641],
                [-87.7996826, 41.8941632], [-87.7996833, 41.8941744], [-87.7995304, 41.8941784],
                [-87.7995311, 41.8940925], [-87.7994863, 41.8940945], [-87.7994829, 41.8939896],
                [-87.7996332, 41.8939912], [-87.7996336, 41.8939985], [-87.799634, 41.8940053],
                [-87.7997169, 41.8940048], [-87.7997386, 41.8939827], [-87.7997887, 41.8939788],
                [-87.7998124, 41.8940013], [-87.7998526, 41.8940101], [-87.7998552, 41.8941514],
                [-87.7998473, 41.8941519], [-87.799846, 41.8941735], [-87.7998302, 41.8941838]]]
    # Its mark: the house's west front, the great shingled gable over the low garden wall.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##...##..',
            '.#########.',
            '###########',
            '###########',
            '#.#######.#',
            '###########']
    # Seen from Forest Avenue, a little north of west, as in most photographs: the gable and the library beside it.
    return {'o': outline, 'p': p, 'v': 110, 'g': mark}
