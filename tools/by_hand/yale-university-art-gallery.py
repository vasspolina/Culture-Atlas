"""Yale University Art Gallery, 1111 Chapel Street, New Haven (Street Hall, Peter B. Wight, 1866; Old Yale Art Gallery,
Egerton Swartwout, 1928; Kahn Building, Louis Kahn, 1953; renovation and rooftop addition, Ennead Architects, 2012).

Three buildings in a row on the north side of Chapel Street, from York Street east to the Old Campus. Sources: the
OpenStreetMap relation "Yale University Art Gallery" (Kahn and Swartwout buildings and the bridge over High Street) and
the way "Street Hall", both checked against Esri aerial imagery, which they fit to a few metres; photographs on
Wikimedia Commons: the Kahn corner at Chapel and York ("Yale University Art Gallery - Louis Kahn (54106261603).jpg"),
the Swartwout building with its tower at High Street ("The Yale University Art Gallery (YUAG) (54106458230).jpg"),
the Kahn roof seen from the School of Architecture (2018), and Street Hall's Chapel Street front ("Daffodils at Street
Hall, Yale University.jpg"); the gallery's architecture page; Architectural Record on the 2012 work (the rooftop
gallery set back 25 ft, 7.6 m, from the parapet; a skylit gallery inside the corner tower).
Published: four storeys for the Kahn Building, its windowless Chapel Street wall and glass York Street wall; the
25 ft setback. Estimated from the photographs: the Kahn Building 19 m to its parapet, its round stair drum on the
roof (place approximate); the Swartwout wing 16 m and its tower 26 m; the rooftop gallery 5 m tall; the bridge 7 to
14 m; Street Hall's walls 10 m, its glazed hipped roofs, the gabled bay on Chapel Street and its corner turret.
Footprints are OpenStreetMap's, simplified. `along` runs east-south-east down Chapel Street from York Street
(along = -38) to the Old Campus (along = 109); High Street crosses between along = 61 and 78. `out` runs south-south-west
toward Chapel Street; the Chapel Street fronts are at out = 7 to 13.
"""

KAHN = [[-72.9312023, 41.3087033], [-72.9313505, 41.3084991], [-72.9309897, 41.3083513], [-72.9309545, 41.3083998],
        [-72.9308053, 41.3083387], [-72.9308312, 41.308303], [-72.9304735, 41.3081566], [-72.9304653, 41.3081678],
        [-72.9303161, 41.3081066], [-72.9302194, 41.3082211], [-72.9301779, 41.308263], [-72.9301464, 41.3083107],
        [-72.93043, 41.308425], [-72.9304549, 41.3083907], [-72.9306847, 41.3084848], [-72.9306961, 41.3084895],
        [-72.9307278, 41.3084458], [-72.9308803, 41.3085082], [-72.9308449, 41.308557], [-72.9310277, 41.3086319],
        [-72.9309473, 41.3087428], [-72.9309944, 41.3087621], [-72.9310749, 41.3086512], [-72.9312023, 41.3087033]]
BRIDGE = [[-72.9301535, 41.3082941], [-72.9299812, 41.3082265], [-72.9300303, 41.3081585], [-72.9300529, 41.3081703],
          [-72.9300804, 41.3081628], [-72.9302166, 41.3082223], [-72.9301768, 41.3082627], [-72.9301535, 41.3082941]]


def draw(h):
    s = h.site(117, 41.30844, -72.93088)
    part = h.part
    p = []
    # Kahn Building (1953): a flat brick-and-glass box, four storeys, blank to Chapel Street, glazed to York Street.
    p.append(part(s.ring([(-37.3, -13.9), (-38.0, 12.0), (-3.6, 13.0), (-3.3, -13.4)]), 0, 19.0))
    # The service stub to the north, toward the sculpture garden.
    p.append(part(s.box(-25.0, -20.5, -27.5, -13.4), 0, 16.0))
    # The low drum over the round stair, on the roof.
    p.append(part(s.circle(-22.0, -3.0, 3.5, 24), 19.0, 20.6))
    # The glazed link between Kahn and Swartwout, set back from Chapel Street at the entrance.
    p.append(part(s.box(-3.6, 11.0, -6.6, 7.2), 0, 19.0))
    # Old Yale Art Gallery (1928): the long arcaded wing on Chapel Street.
    p.append(part(s.ring([(11.0, -11.9), (34.3, -11.5), (34.3, -15.6), (44.6, -15.4), (44.6, 12.7), (10.6, 11.7)]), 0, 16.0))
    # The 2012 rooftop gallery, glass and zinc, set back 7.6 m from the Chapel Street parapet.
    p.append(part(s.box(12.5, 36.0, -11.0, 5.0), 16.0, 21.0))
    # The tower at the corner of High Street, and the lower block behind it.
    p.append(part(s.ring([(44.6, -8.0), (61.0, -8.0), (60.3, -3.4), (58.9, 11.7), (44.6, 12.7)]), 0, 26.0))
    p.append(part(s.box(44.6, 61.2, -15.3, -8.0), 0, 16.0))
    # The enclosed bridge over High Street.
    p.append(part(s.ring([(61.5, -13.1), (77.8, -12.9), (77.5, -4.3), (60.4, -3.6)]), 7.0, 14.0, 2.0, 'gabled'))
    # Street Hall (1866): the galleries under glazed hipped roofs, the gabled bay and turret on Chapel Street.
    p.append(part(s.box(78.0, 98.2, -26.0, 7.0), 0, 16.0, 6.0, 'hipped'))
    p.append(part(s.box(98.2, 109.2, -25.8, -12.4), 0, 15.0, 5.0, 'hipped'))
    p.append(part(s.box(98.2, 103.0, -17.0, 6.5), 0, 13.0, 3.0, 'gabled'))
    p.append(part(s.box(91.8, 98.2, 3.0, 10.4), 0, 18.0, 5.5, 'gabled'))
    p.append(part(s.circle(102.3, 7.0, 1.9, 12), 0, 18.5, 1.5, 'pyramidal'))
    p.append(part(s.circle(77.6, 6.3, 1.4, 12), 0, 12.0))
    street_hall = s.ring([(78.0, -26.0), (109.2, -25.8), (109.2, -12.4), (103.0, -12.4), (103.0, 6.5), (98.2, 6.5),
                          (98.2, 10.4), (91.8, 10.4), (91.8, 7.0), (78.0, 7.0)])
    # Its mark: the Kahn corner, glass to York Street, blank brick with string courses to Chapel Street.
    mark = ['###########',
            '#.#.#.....#',
            '#.#.#.....#',
            '###########',
            '#.#.#.....#',
            '#.#.#.....#',
            '###########',
            '#.#.#.....#',
            '#.#.#.....#',
            '###########',
            '###########']
    # Seen from Chapel Street at York, looking north-east: the Chapel fronts and the Kahn glass wall.
    return {'o': [KAHN, BRIDGE, street_hall], 'p': p, 'v': 40, 'g': mark}
