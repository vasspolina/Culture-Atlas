"""Port Lockroy, Base A, Goudier Island, Antarctica: Bransfield House, the Boatshed and the Nissen hut.

Base A was set up on 11 February 1944 under Operation Tabarin. Its main building, Bransfield House, began as a
prefabricated timber hut from naval stores and was extended and altered several times while the base ran (to 1962);
it is now the museum, shop and post office. The Boatshed and store came later (UKAHT gives 1957). The Nissen hut is a
modern reproduction on the site of the 1944 one, which had collapsed by 1994; the base staff sleep in it. No
architect is recorded. All three are black timber or black corrugated iron with red trim, standing on bare rock.

Bransfield House, as the photographs show it, is one single-storey range on a low rock rise, about 22 m long, its
front (windows, the porch with the red door and the wooden ramp) facing south-east. From south-west to north-east:
a wing with its ridge along the range and a gable at its far end; a gabled bay whose ridge runs back square to the
range, its gable flush with the front and the stove chimney at its peak; the small entrance porch with its own
gable to the front; and the north-east block, set back about 1.5 m, on piers over the falling rock, with a low ridge
along it and two rows of small sash windows.

Sources: no building is mapped in OpenStreetMap (only the museum, post office and flagpole as points at the pin),
and no plan dimensions are published. The layout is from the Antarctic Treaty visitor site guide for Goudier Island
(its plan places Bransfield House on the west side running south-west to north-east, the Boatshed at the north
shore running north-south, and a hut ruin to the east where the Nissen hut now stands) and from Google satellite
imagery (a winter scene with the buildings half buried in snow: a dark mass at the pin, a 9 m by 4 m roof 47 m
north at the shore, a 12 to 14 m long hut about 41 m east). Photographs seen: Wikimedia Commons views of the
front of Bransfield House from the south-east and east (2007 to 2026), the north-east gable end with the Nissen
hut beyond, a panorama taken beside the Nissen hut looking west to Bransfield House, and several views of the
Boatshed from the west, with the sea and the Wiencke Island glacier behind it.

Every number is an estimate: lengths scaled from the doors and windows in the photographs (a door taken as 2.0 m by
0.85 m) and from the satellite image (0.13 m a pixel), heights from the photographs. Bransfield House: the wing
6.6 m by 5.5 m, eaves 2.7 m, ridge 3.5 m; the gabled bay 4.4 m wide and 7 m deep, ridge 3.4 m; the porch 2.6 m
wide; the north-east block 8 m by 6 m, eaves 2.9 m, ridge 3.5 m. Boatshed 9 m by 4 m, eaves 2.3 m, ridge 3.8 m.
Nissen hut 12 m by 5.6 m, 3.0 m high. The bearing of Bransfield House (50 degrees) is from the site guide's plan
and the line of the shore beside it; the satellite image is too blurred to confirm it.

`along` runs north-east along the front of Bransfield House (bearing 50), `out` runs south-east, out of the front;
the origin is the pin, which falls at the porch. The Boatshed and the Nissen hut have frames of their own.
"""


def draw(h):
    s = h.site(50)
    F = 3.0                                    # the front of the wing and the gabled bay
    p = [
        h.part(s.box(-13.6, -7.0, F - 5.5, F), 0, 3.5, 0.8, 'gabled'),      # south-west wing, ridge along
        h.part(s.box(-7.0, -2.6, F - 7.0, F), 0, 3.4, 0.7, 'gabled'),       # gabled bay, ridge running back
        h.part(s.box(-5.0, -4.6, 1.6, 2.0), 3.0, 4.4),                      # its stove chimney, near the front
        h.part(s.box(-2.6, 0.0, -1.5, 1.5), 0, 3.1, 0.5, 'gabled'),         # entrance porch, gable to the front
        h.part(s.box(0.0, 8.0, -4.5, 1.5), 0, 3.5, 0.6, 'gabled'),          # north-east block, set back
        h.part(s.box(5.4, 5.7, -1.3, -1.0), 3.0, 4.0),                      # a stove pipe on it
    ]
    house = s.ring([(-13.6, F), (-2.6, F), (-2.6, 1.5), (8.0, 1.5), (8.0, -4.5), (0.0, -4.5), (0.0, -1.5),
                    (-2.6, -1.5), (-2.6, F - 7.0), (-7.0, F - 7.0), (-7.0, F - 5.5), (-13.6, F - 5.5)])

    # the Boatshed, at the north shore, its long side running a little east of north
    b = _site(h, 20, 15.5, 47.3)
    shed = b.box(-4.5, 4.5, -2.0, 2.0)
    p.append(h.part(shed, 0, 3.8, 1.5, 'gabled'))

    # the Nissen hut, to the east, a half-round shell
    n = _site(h, 80, 41.2, -2.4)
    nissen = n.box(-6.0, 6.0, -2.8, 2.8)
    p.append(h.part(nissen, 0, 3.0, 3.0, 'round'))

    g = ['.....#.....',
         '.....#.....',
         '....###....',
         '...#####...',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '########.##',
         '########.##',
         '...........']
    return {'o': [house, shed, nissen], 'p': p, 'v': 320, 'g': g}


def _site(h, bearing, east, north):
    """A frame of its own for a building standing `east` and `north` metres from the pin."""
    lon, lat = h.site(0).at(north, east)
    return h.site(bearing, lat, lon)
