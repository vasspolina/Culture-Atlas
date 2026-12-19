"""The Walters Art Museum, Baltimore: three buildings joined into one museum on the block between Centre Street and
Mount Vernon Place, west of Charles Street (Washington Place).

- The Charles Street building (William Adams Delano of Delano and Aldrich, 1905 to 1909): a stone palazzo with a
  rusticated ground storey, a blind upper storey and a deep cornice, a copper roof sloping in to the skylit
  sculpture court.
- The Centre Street building (Shepley Bulfinch Richardson and Abbott, 1974; altered by Kallmann McKinnell and Wood,
  1998 to 2001): poured concrete; great slabs cantilevered over a recessed granite base, an upper block and stair
  tower set back above them, and between it and the palazzo the four-storey glass atrium of the Centre Street
  entrance, with a taller concrete block behind it.
- Hackerman House (Niernsee and Neilson, 1849 to 1851; Charles Platt's rear addition, 1892): the Greek Revival
  house at 1 West Mount Vernon Place, its rear wing, and over the old carriage house the gallery with the domed
  skylight that crosses the alley on a bridge to the palazzo's north side.

Sources: the Wikipedia article (architects, dates, the atrium, the bridge and domed gallery); Wikimedia Commons
photographs of the palazzo from Washington Place ("Walters-museum-building.jpg", the east front straight on), from
Centre and Charles ("Walters Art Museum Building.jpg") and from the northeast (Eli Pousson, 2019), of the Centre
Street building from Centre and Cathedral ("Walters Art Museum 2024a.jpg", Pousson's "Centre Street Addition");
a photograph of Hackerman House's front (andrewhopkinsart.blogspot.com, 2012); the Esri World Imagery aerial view,
which gives every footprint, the palazzo's court and skylight, and the dome; OpenStreetMap's parts (levels only).
No heights are published. Estimated: the palazzo 18.5 m to the top of its cornice (the east front straight on is
0.49 times as tall as it is wide, 38 m), the copper roof 2 m above it; Hackerman House 15 m to its cornice (its
front, 19 m wide, scaled the same way); the carriage house 8 m and the domed gallery 13 m (against the palazzo's
string course and cornice in the northeast view); the Centre Street building's slabs to 14 m, its upper block 20 m,
stair tower 22 m and the block behind the atrium 24 m (against lamp posts, and the palazzo, in the photographs);
the atrium 18 m, level with the palazzo's cornice. OpenStreetMap's own parts stood every building at 3.2 m a level
(the palazzo 6.4 m) and gave the palazzo a 9 m strip on its west side that the aerial view shows belongs to the
atrium and the blocks behind it.

`along` runs west along Centre Street from the palazzo's corner at Charles Street (along = 0) to Cathedral Street
(along = -84); `out` runs south, so the buildings lie at negative out: the palazzo's north wall on the alley at
-37.8, Hackerman House's front on Mount Vernon Place at -92.
"""


def draw(h):
    s = h.site(88.5, 39.296422, -76.615857)
    part = h.part
    box = s.box
    p = []
    # The palazzo, 38.5 m by 37.8 m: the stone walls to the cornice, the copper roof sloping in, the court's skylight.
    p.append(part(box(-38.5, 0, -37.8, 0), 0, 18.5))
    p.append(part(box(-38.5, 0, -37.8, 0), 18.5, 20.5, 2.0, 'mansard'))
    p.append(part(box(-26.6, -11.0, -24.7, -12.0), 20.5, 22.5, 2.0, 'pyramidal'))
    # The Centre Street building: the granite base set in, the cantilevered slabs over it, the plant strip on the
    # north, the upper block and the stair tower at the northwest corner.
    p.append(part(box(-82.5, -48.5, -34.0, -1.5), 0, 4.0))
    p.append(part(box(-84.0, -47.0, -35.0, 0), 4.0, 14.0))
    p.append(part(box(-78.5, -55.0, -28.5, -3.0), 14.0, 20.0))
    p.append(part(box(-84.0, -76.5, -35.0, -29.0), 14.0, 22.0))
    # Between it and the palazzo: the lower roofs at the alley, the skylit block set diagonally, the tall block
    # behind the atrium, and the glass atrium of the Centre Street entrance, stepping out to the pavement.
    p.append(part(box(-51.0, -38.5, -37.8, -29.5), 0, 14.0))
    p.append(part(box(-51.0, -38.5, -29.5, -7.0), 0, 18.0))
    p.append(part(s.ring([(-47.5, -29.5), (-41.0, -23.0), (-47.5, -16.5), (-54.0, -23.0)]), 18.0, 21.5, 1.5, 'pyramidal'))
    p.append(part(box(-51.5, -40.0, -17.0, -7.0), 18.0, 24.0))
    p.append(part(box(-51.0, -38.5, -7.0, 2.5), 0, 18.0))
    # The bridge over the alley, from the palazzo to the carriage house.
    p.append(part(box(-12.6, -8.8, -42.4, -37.8), 7.0, 13.0))
    # The carriage house, the domed gallery on it, and the dome.
    p.append(part(box(-20.5, -1.0, -53.5, -42.4), 0, 8.0))
    p.append(part(box(-20.5, -4.0, -53.5, -42.4), 8.0, 13.0))
    p.append(part(s.circle(-10.6, -48.0, 3.4), 13.0, 16.4, 3.4, 'dome'))
    # Hackerman House: Platt's rear wing and the house itself under its low hipped roof.
    p.append(part(box(-20.6, -1.5, -71.5, -53.5), 0, 12.0))
    p.append(part(box(-20.6, -1.5, -92.0, -71.5), 0, 15.0))
    p.append(part(box(-20.6, -1.5, -92.0, -71.5), 15.0, 18.0, 3.0, 'hipped'))
    outline = [s.ring([(0, 0), (0, -37.8), (-8.8, -37.8), (-8.8, -42.4), (-1.0, -42.4), (-1.0, -53.5),
                       (-1.5, -53.5), (-1.5, -92.0), (-20.6, -92.0), (-20.6, -42.4), (-12.6, -42.4),
                       (-12.6, -37.8), (-47.0, -37.8), (-47.0, -35.0), (-84.0, -35.0), (-84.0, 0),
                       (-51.0, 0), (-51.0, 2.5), (-38.5, 2.5), (-38.5, 0)])]
    # Its mark: the palazzo's front on Washington Place, the cornice, the blind upper storey with its two windows,
    # and the great arched door between two arched windows.
    mark = ['###########',
            '.#########.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#########.',
            '###########',
            '.####.####.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    # Seen from Washington Place to the east-south-east, looking at the palazzo's front and up Charles Street.
    return {'o': outline, 'p': p, 'v': 290, 'g': mark}
