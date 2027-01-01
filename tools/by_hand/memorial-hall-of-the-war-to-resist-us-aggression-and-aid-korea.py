"""Memorial Hall of the War to Resist US Aggression and Aid Korea, Yinghua Hill, Dandong (opened 1993 on this site;
the exhibition hall rebuilt and enlarged 2014 to 2020; the memorial tower 1993).

Three structures stand on the hilltop plaza: the long exhibition hall, the round panorama hall joined to its north end
by a bridge, and the memorial tower on a stepped platform at the far end of the plaza, on the hall's axis.
Sources: OpenStreetMap's outlines (way 1217039852, named for the memorial hall; 1217039850, the drum; 1217039851, the
bridge; 1217043373, the tower), which sit on the Esri aerial view within a few metres; photographs on Wikimedia
Commons ("Memorial Hall to Resist U.S. Aggression and Aid Korea.jpg", "...03.jpg", "...04.jpg", the plaza front of the
hall and drum; "Memorial Tower to Resist U.S. Aggression and Aid Korea.jpg", the tower); the English Wikipedia article.
Published: the tower is 53 m (for 1953). From the outlines: the hall 136 by 41 m, the drum 43 m across, the tower's
pedestal 11.7 m square. From photographs (two drone views from the tower's side, the plaza front of hall and drum, the
bridge between them with people under it): the shaft is one smooth taper, about 8 m wide at its foot and 5.5 m under the
eaves, on a pedestal with a sloped foot; the eaves are about 8 m wide (also in the aerial view); the drum has a flat rim
with a very low cone inside it; the hall's glazed ground floor stands back under the stone box from about 17 m left of
the pin to its south-east end, which hangs over; the link between hall and drum is a bridge, open below.
Estimated from people and from the known widths in those photographs: hall and drum 14.5 m above the plaza, the bridge
from 10.5 to 14 m, the recess 5.5 m high and 5 m deep, the tower's pedestal 5.4 m. The hall's back drops down the hillside to
Jinshan Street; that lower storey is not drawn. Everything stands on the plaza level.
`along` runs south-east down the hall's plaza front (bearing 133.2) from the pin; `out` runs south-west from the hall
across the plaza toward the tower; the plaza front is at out = 20.6.
"""


def draw(h):
    s = h.site(133.2)
    part = h.part
    p = []
    # The exhibition hall: one long stone box; the glazed ground floor stands back under its south-eastern part.
    H = 14.5
    hall = s.ring([(-82.8, 20.6), (53.6, 20.5), (55.7, -21.2), (-90.8, -18.9)])
    p.append(part(s.ring([(-82.8, 20.6), (-17, 20.6), (-17, 15.5), (46, 15.5), (46, -21.0), (-90.8, -18.9)]), 0, 5.5))
    p.append(part(hall, 5.5, H))
    # The bridge from the hall to the drum, open below.
    lobby = s.ring([(-43.0, 20.6), (-43.2, 48.1), (-49.7, 46.6), (-56.4, 47.1), (-62.6, 49.7), (-67.7, 54.1),
                    (-71.2, 59.8), (-72.8, 66.4), (-78.3, 43.0), (-82.8, 20.6)])
    p.append(part(lobby, 10.5, 14.0))
    # The panorama hall: a plain drum with a very low cone for a roof.
    da, do, dr = -51.3, 68.1, 21.5
    p.append(part(s.circle(da, do, dr), 0, H))
    p.append(part(s.circle(da, do, dr - 1), H, H + 1.0, 1.0, 'cone'))
    # The memorial tower on its platform: pedestal, the sloped foot, one smooth tapering shaft, the eaved cap, the spire.
    ta, to = 4.3, 168.3
    def sq(half):
        return s.box(ta - half, ta + half, to - half, to + half)
    p.append(part(sq(16.0), 0, 1.8))
    p.append(part(sq(5.85), 1.8, 7.2))
    p.append(part(sq(4.9), 7.2, 12.7, 5.5, 'mansard'))      # its upper part is inside the shaft
    p.append(part(sq(4.05), 7.2, 39.2, 32.0, 'mansard'))    # a mansard closes to 0.65 of its foot: the shaft's taper
    p.append(part(sq(2.9), 39.2, 41.0))
    p.append(part(sq(4.1), 41.0, 45.4, 4.0, 'pyramidal'))
    p.append(part(s.circle(ta, to, 0.35, 8), 45.2, 53.0, 7.8, 'cone'))
    o = [hall, lobby, s.circle(da, do, dr), sq(16.0)]
    # Its mark on the map: the tower, with its eaved cap and spire, on pedestal and platform.
    mark = ['.....#.....',
            '.....#.....',
            '...#####...',
            '....###....',
            '....###....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########']
    # Seen from the far end of the plaza, past the tower, toward the hall's front and the drum.
    return {'o': o, 'p': p, 'v': 70, 'g': mark}
