"""A.M. Qattan Foundation Cultural Centre, Majed Abu Sharar Street, Batn al-Hawa, Al-Tireh, Ramallah (Donaire
Arquitectos, Juan Pedro Donaire; competition won 2012, opened June 2018; about 7,700 m2 of floor on a site of about
6,000 m2).

The building is a square box of offices wrapped in vertical metal fins, four bands high, standing on a long low plinth
of pale stone that lines the street on the north; the plinth holds the galleries, hall and library, with a roof
terrace at its west end and planted courts. South of it a lawn runs down to the lower road; east of it lies the paved
entrance square.

Where it stands: the record's pin (31.89763, 35.20076) is the Foundation's former office in al-Masyoun, about 2.3 km
south-east. The new building is the one OpenStreetMap names "AM Qattan Foundation" (node 5932419385, 31.91014,
35.18163), between Majed Abu Sharar Street and the road below it; its mapped outline (way 1491717332, from Microsoft's
footprints) is skewed and shifted against the aerial view, so the plan is traced from the Esri World Imagery tiles at
zoom 19 instead (corners good to two or three metres).

Sources: the Esri aerial view (the box's roof of solar panels round a square light well, the shadow it throws on the
plinth, the west roof terrace, the lawn and the square); the opening-day photograph of the street side on Archinect
(the box over the stone plinth, looking south-east); the competition elevation and section on Metalocus (2012).
Published: floor area and site area only. Measured from the aerial view: the box about 27.5 by 28 m, the plinth about
55 m along the street and 30 m deep. Estimated: the plinth 4.5 m high above the street, from the photograph (people
against its wall); the box four bands of 4.5 m above it, to 22.5 m, from the photograph and the section's storey
heights; the raised west end of the plinth (one storey, 8 m) from the competition section and the solar panels on it
in the aerial view, not seen in a photograph. The ground falls to the south, so the plinth stands taller on the lawn
side than drawn; the model takes the street as its ground.

`along` runs east-south-east along the street front (bearing 104) from the box's north-west corner; `out` runs
south-south-west, from the street towards the lawn.
"""


def draw(h):
    s = h.site(104, 31.910006, 35.181387)
    part = h.part
    p = []
    # The stone plinth: the west block and the ground under the box.
    p.append(part(s.box(-29, 26, -5, 25), 0, 4.5))
    # East of the box, the plinth along the street (stone screen at the entrance) and its planted roof.
    p.append(part(s.box(26, 46, -6, 12), 0, 4.5))
    # The parapet along the street front of the plinth.
    p.append(part(s.box(-29, 46, -6, -5), 4.5, 5.3))
    # The raised west end, roofed with solar panels.
    p.append(part(s.box(-29, -20, -3, 22), 4.5, 8.0))
    # The box, in its four bands of fins.
    for i in range(4):
        p.append(part(s.box(-1.5, 26, 0, 28), 4.5 + 4.5 * i, 9.0 + 4.5 * i))
    # The plant screen round the light well on the roof.
    p.append(part(s.box(9.5, 15.5, 11, 17), 22.5, 23.3))
    o = [s.ring([(-29, -6), (46, -6), (46, 12), (26, 12), (26, 28), (-1.5, 28), (-1.5, 25), (-29, 25)])]
    g = ['..#######..',
         '..#.#.#.#..',
         '..#######..',
         '..#.#.#.#..',
         '..#######..',
         '..#.#.#.#..',
         '..#######..',
         '###########',
         '###########']
    return {'o': o, 'p': p, 'v': 155, 'g': g}
