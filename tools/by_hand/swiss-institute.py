"""Swiss Institute, 38 Saint Marks Place, New York (built as a bank branch, 1952 or 1954 by the sources; converted for
the Swiss Institute by Selldorf Architects, opened June 2018).

The record is an organisation, but it has a building of its own: the institute occupies the whole of the former bank
on the south-east corner of Saint Marks Place and Second Avenue, its four levels (lower level, ground floor, upper
floor, roof garden) about 700 m2 in all (Selldorf Architects, Archpaper, AIA New York). OpenStreetMap places the
institute's node (arts_centre, name Swiss Institute) on this building, way 241822290 (BIN 1006313, height 9.7 m),
and the record's pin sits on it. There is no mapped file; the outline is that way, a rectangle of 20.5 m along Saint
Marks Place by 10.8 m along Second Avenue. A photograph from the north-west corner (Wikimedia Commons, Swiss Institute
Contemporary Art New York (55381215625).jpg) shows a plain two-storey block of cream brick on a black granite base,
a long glazed bay with aluminium spandrels on the Saint Marks front, glass doors in a limestone-framed bay on the
Second Avenue front, and an iron railing for the roof garden on the parapet over the Second Avenue front. The 9.7 m height is OpenStreetMap's
(NYC building data); the parapet (to 10.2 m) and railing (to 11.2 m) are estimated from the photograph. No roof
bulkhead is drawn: none shows in the photograph. `along` runs east-south-east down Saint Marks Place from the corner
with Second Avenue; `out` runs south-south-west down Second Avenue, into the block.
"""

OUTLINE = [[-73.9874155, 40.7282816], [-73.987435, 40.7282898], [-73.9874703, 40.7283045], [-73.9874951, 40.7283148],
           [-73.9875732, 40.7283474], [-73.9876283, 40.7283704], [-73.9875667, 40.7284558], [-73.9873539, 40.728367],
           [-73.9873662, 40.72835], [-73.9874058, 40.7282951], [-73.9874155, 40.7282816]]


def draw(h):
    # The corner of Saint Marks Place and Second Avenue; the Saint Marks front runs at 119 degrees.
    s = h.site(119.0, 40.7284558, -73.9875667)
    part = h.part
    p = []
    # The two-storey block, to the roof.
    p.append(part(s.box(0, 20.5, 0, 10.8), 0, 9.7))
    # The parapet round the roof: Saint Marks front, Second Avenue front, and the party walls.
    for a0, a1, o0, o1 in ((0, 20.5, 0, 0.4), (0, 0.4, 0, 10.8), (20.1, 20.5, 0, 10.8), (0, 20.5, 10.4, 10.8)):
        p.append(part(s.box(a0, a1, o0, o1), 9.7, 10.2))
    # The roof garden's railing on the Second Avenue parapet, from the corner to the neighbour.
    p.append(part(s.box(0.1, 0.3, 0.4, 10.4), 10.2, 11.2))
    # Its mark: the corner seen from Second Avenue, the railing over the roof, two rows of wide windows.
    mark = ['....#######',
            '....#.#.#.#',
            '###########',
            '#.........#',
            '#.###.###.#',
            '#.###.###.#',
            '#.........#',
            '#.###.#.#.#',
            '#.###.#.#.#',
            '###########']
    # Seen from across the crossing at the north-west corner, looking south-south-east at both fronts.
    return {'o': [OUTLINE], 'p': p, 'v': 164, 'g': mark}
