"""North Carolina Museum of Art, 2110 Blue Ridge Road, Raleigh: the East Building (Edward Durell Stone and Associates
with Holloway-Reeves, 1983) and the West Building (Thomas Phifer and Partners, 2010).

The record's pin, and the coordinates in the museum's Wikipedia article, fall on the East Building; the West Building,
which holds the collection and is the one the museum is known for, stands about 150 m to the north-west. Both are drawn.
OpenStreetMap outlines both well (ways 47838084 "East Building", 99269122 "West Building", from Wake County GIS), which
Esri's aerial photograph confirms corner for corner, but gives them no heights; the outlines are kept here.

West Building: one storey, 127,000 sq ft, its rectangle cut into by courts and pools on every face (Wikipedia); its
anodised aluminium wall panels are 25 ft high and its 360 skylight vaults rise 5 1/2 ft above the ceiling plane
(Architectural Record), under louvres that show over the parapet as rounded white tops (photographs on Wikimedia
Commons: "North Carolina Art Museum - panoramio.jpg", "North Carolina Art Museum Entrance - panoramio.jpg",
"West Building Entrance Canopy.jpg"). Walls 7.6 m (published); the louvre rows to 9.2 m, one row to each 26 ft bay as the
aerial photograph shows them, are estimated. East Building: red brick, two gallery levels below a plaza level, 181,300
sq ft over a 7,600 m2 footprint (published figures); seen in "NC Art Museum.jpg" from the park as a three-storey block.
Its height, 12 m, is estimated, as are the 6 m of the loading dock on its north side.

`along` runs east along the long side of both buildings (bearing 97, the grid both are set on); `out` runs south. The
West Building lies between along = -221 and -84, out = -77 and -11; the East Building between along = -72 and 60,
out = -3 and 96; the pin is at its north edge.
"""


def draw(h):
    s = h.site(97.0, 35.8105, -78.70218)
    part = h.part
    west = [[-78.7045634, 35.8110751], [-78.7045975, 35.8108384], [-78.7044972, 35.8108293], [-78.7044963, 35.8108292],
            [-78.7041402, 35.8107969], [-78.7041038, 35.8110283], [-78.7041034, 35.8110304], [-78.7040963, 35.8110757],
            [-78.7040374, 35.8110696], [-78.7040477, 35.8110045], [-78.7040804, 35.8107965], [-78.7036167, 35.8107485],
            [-78.7035841, 35.8109555], [-78.7034413, 35.8109407], [-78.7033848, 35.8109349], [-78.7033494, 35.8109312],
            [-78.7033828, 35.8107189], [-78.7030924, 35.8106889], [-78.7030463, 35.8109915], [-78.7030855, 35.8109955],
            [-78.7033852, 35.8110263], [-78.7033772, 35.8110775], [-78.7030372, 35.8110423], [-78.7030004, 35.8112755],
            [-78.7036334, 35.811341], [-78.7036786, 35.8110535], [-78.7039088, 35.8110773], [-78.7038636, 35.8113646],
            [-78.7039774, 35.8113761], [-78.7041307, 35.8113923], [-78.7042432, 35.8114039], [-78.7045067, 35.8114312],
            [-78.7045323, 35.8112686], [-78.7042698, 35.8112406], [-78.7042797, 35.8111689], [-78.7042798, 35.8111683],
            [-78.7042964, 35.8110483], [-78.7044583, 35.8110646], [-78.7045634, 35.8110751]]
    east = [[-78.7017862, 35.8104851], [-78.7018416, 35.8101053], [-78.7015725, 35.8100785], [-78.7016064, 35.809853],
            [-78.7018867, 35.8098808], [-78.701885, 35.8098912], [-78.7019414, 35.8098969], [-78.7019428, 35.8098871],
            [-78.7022209, 35.8099148], [-78.7022124, 35.8099709], [-78.7022703, 35.8099767], [-78.7022858, 35.809873],
            [-78.7022213, 35.8098666], [-78.7022552, 35.8096406], [-78.70253, 35.809668], [-78.7025127, 35.809783],
            [-78.7025822, 35.8098578], [-78.702634, 35.8098629], [-78.7026276, 35.8099056], [-78.7027629, 35.809919],
            [-78.702747, 35.8100248], [-78.7028608, 35.8101475], [-78.703033, 35.8101653], [-78.7030042, 35.8103138],
            [-78.7030005, 35.8103263], [-78.7029908, 35.8103813], [-78.7029082, 35.8103747], [-78.7027565, 35.8103626],
            [-78.7027492, 35.8104149], [-78.7028168, 35.8104213], [-78.7028123, 35.8104517], [-78.7027001, 35.8105238],
            [-78.7022637, 35.8104774], [-78.7022545, 35.8105349], [-78.7017862, 35.8104851]]
    dock = [[-78.702316, 35.8105799], [-78.7023147, 35.8105888], [-78.702251, 35.8105814], [-78.702258, 35.8105407],
            [-78.7025249, 35.8105682], [-78.7024939, 35.8107747], [-78.7023947, 35.8107648], [-78.7024209, 35.8105902],
            [-78.702316, 35.8105799]]
    p = []
    # The West Building: the aluminium walls, 25 ft high, all round the outline with its courts.
    p.append(part(west, 0, 7.6))
    # Its roof: rows of louvres over the skylight vaults, running east and west, one to each 26 ft bay.
    # The blocks between the courts, as (along from, along to, out from, out to), read off the outline.
    blocks = [(-221.3, -179.6, -37.3, -11.0),    # south-west
              (-221.2, -197.2, -77.2, -59.0),    # north-west arm
              (-197.2, -162.7, -77.1, -37.3),    # north-west
              (-174.2, -132.1, -44.8, -11.8),    # the middle, south of the spine
              (-132.1, -110.6, -44.8, -34.9),    # the spine over the south-east court
              (-110.6, -84.3, -44.8, -10.9),     # south-east
              (-141.7, -84.1, -76.8, -50.5),     # north-east
              (-141.7, -115.1, -50.5, -44.8)]    # the link to the north-east block
    for a0, a1, o0, o1 in blocks:
        n = max(1, round((o1 - o0) / 7.9))
        bay = (o1 - o0) / n
        for i in range(n):
            b0 = o0 + i * bay
            p.append(part(s.box(a0 + 1.2, a1 - 1.2, b0 + 0.9, b0 + bay - 0.9), 7.6, 9.2, 1.6, 'round'))
    # The East Building: brick, flat-roofed, at one estimated height; its loading dock on the north side.
    p.append(part(east, 0, 12.0))
    p.append(part(dock, 0, 6.0))
    # Its mark: the West Building from the park, white panels with their seams, a court cut into the face,
    # and the rounded louvres over the parapet.
    mark = ['.##..##..##',
            '###########',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '###########']
    # Seen from the park to the south, looking north at the south faces of both buildings.
    return {'o': [west, east, dock], 'p': p, 'v': 7, 'g': mark}
