"""Henry Art Gallery, University of Washington, Seattle: the 1927 Gould building and the 1997 Gwathmey Siegel wing.

The original Henry (Carl F. Gould of Bebb and Gould, opened February 1927) is a two-storey brick box with Gothic arched
openings, corner bays and a parapet, standing on the west edge of the campus above 15th Avenue NE at NE 41st Street.
Gwathmey Siegel & Associates added a three-storey wing in 1993-97 (stainless steel, board-formed concrete, cast stone),
built into the slope from the street up to the campus plaza: a long barrel-vaulted bar along the campus (east) side with
the entry canopy at its south end, three glass skylight cubes and three glass pyramids on the plaza, and below them the
top-lit main gallery whose curved roof falls toward the street. The sculpture court opens to 15th Avenue between the
Gould building and the main gallery; the footbridge over 15th Avenue lands at its south edge. James Turrell's Skyspace
"Light Reign" (2003) stands in the court: an elliptical pavilion raised about eleven feet on two concrete columns.

Sources: OpenStreetMap (way 54029687 the Gould building, ways 491994825-491994834 and 1117896576 the 1997 wing, way
1117896577 "Light Reign"), kept below as mapped; the Gwathmey Siegel project sheet (site plan, sections through the
sculpture terrace and the main gallery, aerial view from 15th Avenue, plaza view north to the entry); Wikimedia Commons
photographs of the Gould building from NE 41st Street & 15th Avenue (HAG2.JPG) and of the barrel bar from the campus
(Henry Art Gallery 01.jpg); henryart.org and UW pages on the Skyspace.
Published: 10,000 sq ft two-storey original, 37,500 sq ft three-storey addition, Skyspace raised eleven feet (3.4 m).
As mapped (kept): every footprint, the Gould building 12.8 m, wing base 6.4 m, barrel bar 11.1 m with a 1.5 m vault,
the main gallery's skillion roof, the skylight cubes 9.6 m, heights measured from 15th Avenue (the plaza is about one
storey higher). Estimated: corner bays of the Gould building 13.8 m (photograph), its four hipped roof lanterns (site
plan) 1 m above the roof, the three plaza pyramids (about 2.4 m wide, 2.6 m tall on 0.8 m drums), the Skyspace's
height (3.4 m to 7.2 m with a 0.8 m domed top) and its columns.

Frame: origin at the record's pin, which lies on the Gould building; `along` runs due north along 15th Avenue, `out`
runs east, from the street (out < 0) to the campus. The Gould facade, the court and the Skyspace face 15th Avenue to
the west, so the camera looks east-south-east, as from the corner of NE 41st Street.
"""

OUTLINE = [[-122.311629,47.656241],[-122.311627,47.656353],[-122.311854,47.656355],[-122.311853,47.65642],[-122.311836,47.65642],[-122.311831,47.656631],[-122.31184,47.656631],[-122.311839,47.656674],[-122.31183,47.656674],[-122.31183,47.656684],[-122.311589,47.656682],[-122.311587,47.656744],[-122.31145,47.656743],[-122.311469,47.655844],[-122.311612,47.655846],[-122.311611,47.655932],[-122.311812,47.655934],[-122.311819,47.655953],[-122.311843,47.655965],[-122.311858,47.655968],[-122.311858,47.655997],[-122.311898,47.655997],[-122.311894,47.656179],[-122.311852,47.656179],[-122.31185,47.656244],[-122.311629,47.656241]]

# OpenStreetMap's parts as mapped (ring, base, top, roof height, roof shape, roof direction)
MAPPED = [
    # Gould building (1927), brick
    ([[-122.311629,47.656672],[-122.311629,47.656682],[-122.31183,47.656684],[-122.31183,47.656674],[-122.311839,47.656674],[-122.31184,47.656631],[-122.311831,47.656631],[-122.311836,47.65642],[-122.311853,47.65642],[-122.311854,47.656355],[-122.311627,47.656353],[-122.311626,47.656418],[-122.311634,47.656418],[-122.31163,47.656629],[-122.311621,47.656629],[-122.31162,47.656672],[-122.311629,47.656672]], 0, 12.8, 0, '', None),
    # glass skylight cube
    ([[-122.311505,47.656133],[-122.311562,47.656134],[-122.311561,47.656157],[-122.311505,47.656156],[-122.311505,47.656133]], 0, 9.6, 0, '', None),
    # glass skylight cube
    ([[-122.311507,47.656073],[-122.311563,47.656074],[-122.311563,47.656097],[-122.311506,47.656096],[-122.311507,47.656073]], 0, 9.6, 0, '', None),
    # glass skylight cube
    ([[-122.311508,47.656012],[-122.311564,47.656013],[-122.311564,47.656036],[-122.311508,47.656035],[-122.311508,47.656012]], 0, 9.6, 0, '', None),
    # south end block, stone roof
    ([[-122.311611,47.655932],[-122.31161,47.655951],[-122.311499,47.65595],[-122.3115,47.655938],[-122.311467,47.655938],[-122.311469,47.655844],[-122.311612,47.655846],[-122.311611,47.655932]], 0, 9.6, 0, '', None),
    # stone strip east of the Gould building
    ([[-122.311494,47.656209],[-122.31163,47.656227],[-122.311626,47.656418],[-122.311634,47.656418],[-122.31163,47.656629],[-122.311621,47.656629],[-122.31162,47.656672],[-122.311629,47.656672],[-122.311629,47.656682],[-122.311589,47.656682],[-122.311598,47.656234],[-122.311494,47.656233],[-122.311494,47.656209]], 0, 9.6, 0, '', None),
    # barrel-vaulted bar (1997)
    ([[-122.311598,47.656234],[-122.31146,47.656233],[-122.31145,47.656743],[-122.311587,47.656744],[-122.311598,47.656234]], 0, 11.1, 1.5, 'round', None),
    # main gallery, skillion roof sloping west
    ([[-122.311852,47.656179],[-122.311628,47.656177],[-122.311632,47.655995],[-122.311898,47.655997],[-122.311894,47.656179],[-122.311852,47.656179]], 0, 6.4, 3.2, 'skillion', 270),
    # base of the 1997 wing
    ([[-122.311494,47.656209],[-122.311494,47.656233],[-122.31146,47.656233],[-122.31147,47.655842],[-122.311612,47.655846],[-122.311611,47.655932],[-122.311812,47.655934],[-122.311819,47.655953],[-122.311843,47.655965],[-122.311858,47.655968],[-122.311858,47.655997],[-122.311632,47.655995],[-122.311628,47.656177],[-122.311852,47.656179],[-122.31185,47.656244],[-122.311629,47.656241],[-122.31163,47.656227],[-122.311494,47.656209]], 0, 6.4, 0, '', None),
]

# James Turrell's Skyspace "Light Reign" (2003), OSM way 1117896577: an ellipse about 8.6 m by 6.5 m
SKYSPACE = [[-122.3117442,47.6562718],[-122.3117197,47.6562735],[-122.3116996,47.6562796],[-122.3116874,47.6562896],[-122.311685,47.6563028],[-122.3116908,47.6563135],[-122.3117056,47.6563223],[-122.3117258,47.656328],[-122.3117415,47.6563301],[-122.311765,47.6563277],[-122.3117841,47.6563216],[-122.3117946,47.656315],[-122.3118006,47.6563048],[-122.3118003,47.6562954],[-122.3117956,47.6562872],[-122.3117802,47.6562779],[-122.3117622,47.6562734],[-122.3117442,47.6562718]]


def draw(h):
    s = h.site(0)
    parts = [[[ring], base, top, roof, shape, direction, 0] for ring, base, top, roof, shape, direction in MAPPED]

    def box(lon0, lon1, lat0, lat1):
        a0, o0 = s.of([lon0, lat0])
        a1, o1 = s.of([lon1, lat1])
        return s.box(min(a0, a1), max(a0, a1), min(o0, o1), max(o0, o1))

    # Gould building: the corner bays at both ends rise above the parapet (photograph from NE 41st Street)
    parts.append(h.part(box(-122.31184, -122.31162, 47.656631, 47.656684), 12.8, 13.8))
    parts.append(h.part(box(-122.311854, -122.311627, 47.656355, 47.65642), 12.8, 13.8))
    # its four hipped skylight lanterns, long across the building (site plan)
    a_s, _ = s.of([-122.3117, 47.65642])
    a_n, _ = s.of([-122.3117, 47.656631])
    _, o_w = s.of([-122.311831, 47.6565])
    _, o_e = s.of([-122.311634, 47.6565])
    step = (a_n - a_s) / 4
    for i in range(4):
        c = a_s + step * (i + 0.5)
        parts.append(h.part(s.box(c - 1.8, c + 1.8, o_w + 3, o_e - 3), 12.8, 13.8, 1.0, 'hipped'))

    # three glass pyramids on cast-stone drums along the plaza walk (plaza view north to the entry)
    for lat in (47.65610, 47.656155, 47.65621):
        a, o = s.of([-122.31161, lat])
        parts.append(h.part(s.circle(a, o, 1.4, 16), 6.4, 7.2))
        parts.append(h.part(s.box(a - 1.2, a + 1.2, o - 1.2, o + 1.2), 7.2, 9.8, 2.6, 'pyramidal'))

    # Light Reign: raised eleven feet on two concrete columns in the sculpture court
    ca, co = s.of([-122.3117428, 47.656301])
    for d in (-1.8, 1.8):
        parts.append(h.part(s.box(ca - 0.4, ca + 0.4, co + d - 0.4, co + d + 0.4), 0, 3.4))
    parts.append(h.part(SKYSPACE, 3.4, 7.2, 0.8, 'dome'))

    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 110,
        'g': [
            '...........',
            '#.........#',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '...........',
        ],
    }
