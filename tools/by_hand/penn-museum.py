"""Penn Museum (University of Pennsylvania Museum of Archaeology and Anthropology), 3260 South Street, Philadelphia.

Wilson Eyre, Cope & Stewardson and Frank Miles Day: first phase 1899, the rotunda 1915, the Coxe wing (Charles Klauder)
1926, the Sharpe and administrative wings 1929; the Academic Wing by Mitchell/Giurgola 1971; the Mainwaring wing 2002.
Only about a third of the planned building was ever put up.

Sources: OpenStreetMap's outline (relation 5231601, "Penn Museum", one height of 4 levels), which fits the building
in Esri's aerial view; that aerial view; the photographs on Wikimedia Commons of the Warden Garden and its main
entrance ("Penn Museum's Warden Garden and Main Entrance, Summer 2012.jpg", "MuseumFacade.JPG"), of the rotunda from
the inner court ("Edificio Penn University Museum 01.JPG") and from the street in 1918, and the 1915 view of the
garden front (Popular Science Monthly v.86). Published: the rotunda's hall is ninety feet across and ninety feet high
(27.4 m, Wikipedia). Everything else is estimated from the photographs and the aerial view: the rotunda's three
set-back drums and low roof to about 33 m at the lantern, the two-storey garden ranges (eaves 11 m, ridges 15 m),
the gabled entrance pavilion (19.5 m), the taller Coxe and Sharpe ranges, and the flat red-roofed Academic Wing
(15 m), whose height no source gives.

`along` runs south-east from the rotunda down the length of the building, parallel to South Street; `out` runs
square to it, away from the street (negative `out` is toward South Street, where the Warden Garden opens between the
two arms that end in round pavilions). The frame's origin is the record's pin, which stands inside the rotunda.
"""

OUTER = [(-75.191634, 39.949994), (-75.191615, 39.950015), (-75.191615, 39.950063), (-75.191659, 39.950088),
         (-75.191720, 39.950075), (-75.191735, 39.950062), (-75.191757, 39.950074), (-75.191864, 39.949987),
         (-75.191845, 39.949975), (-75.192021, 39.949831), (-75.192047, 39.949848), (-75.192196, 39.949724),
         (-75.192040, 39.949617), (-75.192019, 39.949635), (-75.191896, 39.949547), (-75.192060, 39.949419),
         (-75.192110, 39.949417), (-75.192165, 39.949390), (-75.192215, 39.949344), (-75.192233, 39.949264),
         (-75.192207, 39.949205), (-75.192137, 39.949162), (-75.192072, 39.949143), (-75.191150, 39.948476),
         (-75.190339, 39.949137), (-75.190489, 39.949247), (-75.190822, 39.948975), (-75.191370, 39.949369),
         (-75.191195, 39.949514), (-75.191175, 39.949502), (-75.191065, 39.949595), (-75.191083, 39.949606),
         (-75.191065, 39.949623), (-75.191072, 39.949666), (-75.191108, 39.949694), (-75.191172, 39.949695),
         (-75.191189, 39.949681), (-75.191209, 39.949692), (-75.191318, 39.949601), (-75.191306, 39.949590),
         (-75.191475, 39.949444), (-75.191503, 39.949463), (-75.191515, 39.949453), (-75.191644, 39.949541),
         (-75.191604, 39.949574), (-75.191669, 39.949621), (-75.191731, 39.949666), (-75.191771, 39.949633),
         (-75.191905, 39.949725), (-75.191889, 39.949736), (-75.191918, 39.949757), (-75.191740, 39.949900),
         (-75.191721, 39.949891), (-75.191686, 39.949919), (-75.191668, 39.949911), (-75.191635, 39.949935),
         (-75.191651, 39.949948), (-75.191614, 39.949978)]
# The inner court closed in by the Academic Wing.
COURT = [(-75.191862, 39.949308), (-75.191567, 39.949098), (-75.191615, 39.949059), (-75.191532, 39.949044),
         (-75.191216, 39.948826), (-75.190948, 39.948853), (-75.191144, 39.949004), (-75.191225, 39.948985),
         (-75.191297, 39.949040), (-75.191294, 39.949101), (-75.191514, 39.949258), (-75.191630, 39.949340),
         (-75.191612, 39.949355), (-75.191751, 39.949453), (-75.191794, 39.949418), (-75.191759, 39.949393)]


def draw(h):
    s = h.site(133)
    part = h.part
    p = []
    # The rotunda (Harrison Rotunda, 1915): a broad brick drum, a set-back clerestory of arched windows, an attic
    # ring, a low tiled roof and the small round lantern.
    ra, ro = 1.0, 2.0
    p.append(part(s.circle(ra, ro, 16.0), 0, 19.0))
    p.append(part(s.circle(ra, ro, 15.0), 19.0, 24.5))
    p.append(part(s.circle(ra, ro, 14.0), 24.5, 27.5))
    p.append(part(s.circle(ra, ro, 12.5), 27.5, 30.5, 3.0, 'cone'))
    p.append(part(s.circle(ra, ro, 3.2, 16), 30.0, 33.0, 1.6, 'dome'))
    # The block that links the rotunda to the garden front, its gable standing behind the entrance pavilion.
    p.append(part(s.box(-11.5, 5, -31, -9), 0, 20.5, 5.0, 'gabled'))
    # The garden front: the two-storey range either side of the entrance, under deep tiled hipped roofs.
    p.append(part(s.box(-27, 20.7, -45, -30), 0, 15.0, 4.0, 'hipped'))
    # The entrance pavilion facing the Warden Garden, its gable to the pool, and the stair hall in front of it.
    p.append(part(s.box(-10, 5, -46, -28), 0, 19.5, 4.0, 'gabled'))
    p.append(part(s.box(-9.8, 4.8, -48, -45), 0, 5.5))
    # North-west range, from the rotunda to the north arm, and the square pavilion at the arm's corner.
    p.append(part(s.box(-43.3, -11.5, -45, -25.8), 0, 15.0, 4.0, 'hipped'))
    p.append(part(s.box(-43.3, -27, -46, -29), 0, 18.0, 5.0, 'pyramidal'))
    # The north arm and its round pavilion toward South Street.
    p.append(part(s.box(-40.5, -26.3, -45, -80), 0, 15.0, 4.0, 'hipped'))
    p.append(part(s.circle(-34.5, -80.5, 6.8, 24), 0, 12.0, 3.5, 'cone'))
    # The east arm, its corner pavilion and its round pavilion.
    p.append(part(s.box(20.7, 37.2, -45, -81), 0, 15.0, 4.0, 'hipped'))
    p.append(part(s.box(20.7, 37.2, -46, -29), 0, 18.0, 5.0, 'pyramidal'))
    p.append(part(s.circle(29.0, -81.0, 7.3, 24), 0, 12.0, 3.5, 'cone'))
    # The Sharpe range between the open Stoner court and the inner court, under one long hipped roof.
    p.append(part(s.box(37.2, 99.3, -45, -29.5), 0, 17.0, 4.0, 'hipped'))
    # The administrative wing on the far side of the Stoner court.
    p.append(part(s.box(99.3, 117.0, -86.0, -45), 0, 15.0, 4.0, 'hipped'))
    # The Coxe wing along the back, from the rotunda to the Academic Wing: tall galleries under a dark hipped roof.
    p.append(part(s.box(8.5, 60, -10.5, 15.0), 0, 19.0, 4.5, 'hipped'))
    # The Academic Wing (1971): flat red roofs round the south-east corner, closing the inner court.
    p.append(part(s.ring([(60, 15.0), (117.0, 15.0), (117.0, -45), (100, -45), (100, -28), (86, -10), (60, -10)]), 0, 15.0))
    o = [[[x, y] for x, y in OUTER], [[x, y] for x, y in COURT]]
    for r in o:
        r.append(r[0])
    # Its mark: the entrance pavilion's gable with the round window and the arched door, between the garden ranges.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...##.##...',
            '...#####...',
            '####...####',
            '####...####',
            '####...####',
            '###########']
    # Seen from South Street across the Warden Garden: the camera looks south-west at the entrance.
    return {'o': o, 'p': p, 'v': 223, 'g': mark}
