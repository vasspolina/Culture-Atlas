"""Memorial Hall of the War to Resist US Aggression and Aid Korea, Yinghua Hill, Dandong (opened 1993 on this site;
the exhibition hall rebuilt and enlarged 2014 to 2020; the memorial tower 1993).

Three structures stand on the hilltop plaza: the long exhibition hall, the round panorama hall joined to its north end
by a lower glazed lobby, and the memorial tower on a stepped platform at the far end of the plaza, on the hall's axis.
Sources: OpenStreetMap's outlines (way 1217039852, named for the memorial hall; 1217039850, the drum; 1217039851, the
lobby roof; 1217043373, the tower), which sit on the Esri aerial view within a few metres; photographs on Wikimedia
Commons ("Memorial Hall to Resist U.S. Aggression and Aid Korea.jpg", "...03.jpg", "...04.jpg", the plaza front of the
hall and drum; "Memorial Tower to Resist U.S. Aggression and Aid Korea.jpg", the tower); the English Wikipedia article.
Published: the tower is 53 m (for 1953); the panorama painting inside the drum is 16 m high and 132 m round. From the
outlines: the hall 136 by 41 m, the drum 43 m across, the tower shaft 11.7 m square. Estimated from the photographs and
the shadows in the aerial view: the hall 18 m above the plaza, the lobby 15 m, the drum 17 m with a low cone and lantern
to 20.5 m, the tower's pedestal, taper and cap. The hall's back drops down the hillside to Jinshan Street; that lower
storey is not drawn (no photograph of it was seen). Everything stands on the plaza level.
`along` runs south-east down the hall's plaza front (bearing 133.2) from the pin; `out` runs south-west from the hall
across the plaza toward the tower; the plaza front is at out = 20.6.
"""


def draw(h):
    s = h.site(133.2)
    part = h.part
    p = []
    # The exhibition hall: one long stone box, as OpenStreetMap outlines it.
    hall = s.ring([(-82.8, 20.6), (53.6, 20.5), (55.7, -21.2), (-90.8, -18.9)])
    p.append(part(hall, 0, 18.0))
    # Plant housings on the roof, set back from the plaza front, as the aerial view shows them.
    p.append(part(s.box(2, 34, -16, -3), 18.0, 20.0))
    p.append(part(s.box(-60, -40, -14, -4), 18.0, 19.8))
    # The glazed lobby between the hall and the drum, lower than both.
    lobby = s.ring([(-43.0, 20.6), (-43.2, 48.1), (-49.7, 46.6), (-56.4, 47.1), (-62.6, 49.7), (-67.7, 54.1),
                    (-71.2, 59.8), (-72.8, 66.4), (-72.3, 73.1), (-78.3, 43.0), (-82.8, 20.6)])
    p.append(part(lobby, 0, 15.0))
    # The panorama hall: a plain drum, a low cone roof and the lantern over the viewing platform.
    da, do, dr = -51.3, 68.1, 21.5
    p.append(part(s.circle(da, do, dr), 0, 19.5, 2.5, 'cone'))
    p.append(part(s.circle(da, do, 3.5, 16), 18.0, 20.5))
    # The memorial tower on its platform: pedestal, a tapering shaft, the eaved cap and the spire.
    ta, to = 4.3, 168.3
    def sq(half):
        return s.box(ta - half, ta + half, to - half, to + half)
    p.append(part(sq(16.0), 0, 1.8))
    p.append(part(sq(8.2), 1.8, 8.5))
    p.append(part(sq(7.0), 8.5, 10.5))
    z = 10.5
    for half, top in ((5.85, 18.5), (5.5, 26.5), (5.1, 34.5), (4.7, 41.5)):
        p.append(part(sq(half), z, top))
        z = top
    p.append(part(sq(4.6), 41.5, 43.6))
    p.append(part(sq(6.0), 43.6, 46.0, 2.0, 'hipped'))
    p.append(part(sq(0.6), 46.0, 47.0))
    p.append(part(s.circle(ta, to, 0.35, 8), 47.0, 53.0, 6.0, 'cone'))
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
