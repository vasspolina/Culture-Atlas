"""Oyoun (2020 to 2024; before it the Werkstatt der Kulturen, since November 2025 the Junges Tanzhaus Berlin),
Lucy-Lameck-Strasse 32 (formerly Wissmannstrasse 32), Neukoelln: a building of the former Bergschloss brewery, a
listed complex built 1850 to 1902 (architects Hanner and Hering, per German Wikipedia), later a Schultheiss site
closed in 1975. A four-storey rendered block with a five-storey octagonal corner tower under a steep pyramid.

The record's pin (52.482, 13.4338) lies about 730 m east-south-east, on the Neukoelln Arcaden; the building stands at
52.48385, 13.42285 (the Berlin address point for no. 32). OpenStreetMap maps it as way 83676055 (building, 4 levels,
brick, roof:levels 1, disused:amenity arts_centre) with parts 529226866 (4 levels) and 529226872 (5 levels, pyramidal:
the tower); those rings are used here as they are. They agree with the Esri aerial view (about 32 by 21 m, the tower
with its red roof at the north-east corner, a lower flat roof over the south half, a sloped roof strip with dormers
over the north half). Photographs: Wikimedia Commons "Wissmannstrasse-31-33-1.JPG" (the tower corner from the
north-east: four storeys, a curved gable with an arched window on the street front, the long north front behind a
fence) and "WdK 1-Wissmannstr. 31 - 42" (the tower top above the trees of the street).
Published: the plan (OSM), the storey counts. Estimated: eaves 18 m (a high ground floor and three of about 4 m),
the tower body to 22.5 m and its spire to 28 m (scaled from the photograph against the tower's 6.2 m width), the low
roof over the north half and the street gable (position from the photograph, about 21.5 m high).
Frame: h.site(0) at the address point: `along` runs north, `out` runs east, towards Lucy-Lameck-Strasse, which passes
about 15 m in front of the east wall.
"""

OUTLINE = [[13.4228421, 52.4839251], [13.422842, 52.4839278], [13.4228591, 52.4839397], [13.4229141, 52.4839401],
           [13.4229342, 52.4839288], [13.4229344, 52.4838954], [13.4229165, 52.4838844], [13.4229112, 52.4838843],
           [13.4229159, 52.4837395], [13.422536, 52.4837349], [13.4225359, 52.4837374], [13.4224562, 52.4837364],
           [13.4224549, 52.4837761], [13.4224516, 52.4838788], [13.422451, 52.4839199], [13.422532, 52.4839197],
           [13.4225317, 52.4839412], [13.4226172, 52.4839419], [13.4226179, 52.4839223], [13.4228421, 52.4839251]]
BLOCK = [[13.422451, 52.4839199], [13.4224516, 52.4838788], [13.4224549, 52.4837761], [13.4224562, 52.4837364],
         [13.4225359, 52.4837374], [13.422536, 52.4837349], [13.4229159, 52.4837395], [13.4229112, 52.4838843],
         [13.4228625, 52.4838839], [13.4228427, 52.4838966], [13.4228421, 52.4839251], [13.4226179, 52.4839223],
         [13.4226172, 52.4839419], [13.4225317, 52.4839412], [13.422532, 52.4839197], [13.422451, 52.4839199]]
TOWER = [[13.4228591, 52.4839397], [13.4229141, 52.4839401], [13.4229342, 52.4839288], [13.4229344, 52.4838954],
         [13.4229165, 52.4838844], [13.4229112, 52.4838843], [13.4228625, 52.4838839], [13.4228427, 52.4838966],
         [13.4228421, 52.4839251], [13.4228591, 52.4839397]]


def draw(h):
    s = h.site(0, 52.48385, 13.42285)
    part = h.part
    p = []
    # The four-storey block (OSM part 529226866), with the projecting stair bays on the north side.
    p.append(part(BLOCK, 0, 18.0))
    # The sloped roof over the north half, seen in the aerial view as a ridge with dormers.
    p.append(part(s.box(-2.0, 8.0, -26.5, 4.0), 18.0, 21.0, 3.0, 'hipped'))
    # The curved gable with the arched window on the street front, shown as a gabled bay facing east.
    p.append(part(s.box(-7.5, -1.0, -4.0, 4.3), 18.0, 21.5, 3.5, 'gabled'))
    # The octagonal corner tower (OSM part 529226872): five storeys and a steep pyramid.
    p.append(part(TOWER, 0, 22.5))
    p.append(part(TOWER, 22.5, 28.0, 5.5, 'pyramidal'))
    # Its mark: the corner tower with its spire beside the gabled block.
    mark = ['........#..',
            '.......###.',
            '.......###.',
            '...#...#.#.',
            '..###..###.',
            '#######.#.#',
            '#.#.#.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from Lucy-Lameck-Strasse to the north-east, looking south-west at the tower corner.
    return {'o': [OUTLINE], 'p': p, 'v': 225, 'g': mark}
