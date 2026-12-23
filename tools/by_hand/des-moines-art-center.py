"""Des Moines Art Center, 4700 Grand Avenue, Greenwood Park (Eliel Saarinen, 1948; I. M. Pei, 1968; Richard Meier, 1985).

Three joined buildings, as OpenStreetMap outlines them (ways 297681463 Saarinen, 303567364 Pei, 297681461 Meier,
297681462 Art Studios), checked against Esri aerial imagery, which they fit. Massing from photographs of the Meier
addition from the north, east and west and of the join of all three on the west side (Bluffton University's Iowa
pages, M. Sullivan) and the Art Center's own architecture pages: Saarinen's low Lannon-stone galleries snake round a
courtyard with a reflecting pool, the entrance on the east with a curved canopy; Pei's concrete sculpture wing closes
the courtyard on the south, set into the slope, with a butterfly roof that is the only thing to rise above the Saarinen
galleries; Meier's white panelled pavilion stands at the northwest toward Grand Avenue, a grey granite-clad block of
three storeys rising out of white curved volumes, a quarter-round terrace on its east, and two small white pieces at
the southwest where the three buildings meet.
No heights are published. Estimated: Saarinen galleries 7.5 m; Pei wing 9.5 m, its butterfly roof wings to 12.5 m;
Meier white volumes 10.5 m, the curved-top volume 12.5 m, the granite block 15 m; the studios 5 m.
`along` runs east, with the Saarinen north wing (bearing 96); `out` runs south, away from Grand Avenue.
"""

def draw(h):
    s = h.site(96)
    part = h.part
    k, lat, lon = s.k, s.lat, s.lon

    def ring(en):
        r = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in en]
        return r + [r[0]]

    def box(e0, e1, n0, n1):
        # a box in the frame, given by its corners in metres east and north of the pin
        a = [s.of(ring([(e, n)])[0]) for e, n in ((e0, n0), (e1, n0), (e1, n1), (e0, n1))]
        return s.ring(a)

    saarinen = [(-57.7, 11.7), (-48.8, 12.6), (-44.0, 13.1), (-12.3, 16.4), (-13.0, 23.5), (4.0, 25.3), (6.1, 5.3),
                (9.5, 5.6), (10.4, 6.0), (11.9, 2.7), (11.2, -1.3), (9.5, -1.0), (5.3, -1.4), (7.4, -23.3), (8.3, -32.6),
                (-8.3, -34.2), (-9.0, -27.0), (-9.3, -23.8), (-11.9, 3.0), (-37.3, 0.6), (-36.9, -3.3), (-35.9, -3.6),
                (-35.1, -5.1), (-35.1, -6.2), (-36.1, -7.2), (-35.9, -8.9), (-40.5, -9.4), (-39.9, -14.5), (-44.6, -15.1),
                (-43.5, -25.1), (-47.2, -25.5), (-50.9, -25.9), (-52.6, -26.0), (-53.2, -18.6), (-58.1, -18.9),
                (-59.7, -16.7), (-60.7, -16.5), (-61.2, -11.6), (-62.6, -11.7), (-63.6, -2.9), (-61.0, -2.7),
                (-61.1, -1.4), (-57.5, -1.0), (-57.8, 1.6), (-57.9, 2.9), (-56.8, 3.4)]
    pei = [(-26.1, -22.9), (-26.4, -19.9), (-26.1, -18.9), (-24.8, -18.1), (-23.4, -18.0), (-22.0, -18.6), (-21.6, -19.5),
           (-21.3, -22.4), (-16.9, -21.9), (-16.6, -24.5), (-9.3, -23.8), (-9.0, -27.0), (-16.3, -27.6), (-14.3, -47.0),
           (-13.1, -46.9), (-12.9, -49.3), (-14.0, -49.4), (-12.8, -60.6), (-36.5, -63.0), (-39.9, -30.2), (-43.9, -30.6),
           (-43.4, -35.2), (-53.2, -36.2), (-54.1, -27.6), (-50.8, -27.3), (-50.9, -25.9), (-47.2, -25.5), (-47.0, -26.9),
           (-40.1, -26.1), (-40.3, -24.3)]
    meier = [(-48.8, 12.6), (-44.0, 13.1), (-44.3, 22.7), (-42.1, 22.8), (-39.8, 23.7), (-37.7, 24.8), (-36.1, 26.6),
             (-35.0, 28.7), (-34.6, 30.6), (-34.6, 32.1), (-31.9, 32.4), (-32.2, 35.1), (-29.3, 35.3), (-30.2, 41.2),
             (-29.8, 41.3), (-30.1, 44.0), (-31.7, 43.8), (-32.2, 47.9), (-35.1, 48.6), (-38.1, 48.3), (-40.0, 47.2),
             (-41.2, 45.7), (-43.7, 45.4), (-44.8, 44.1), (-48.9, 43.6), (-48.7, 41.2), (-51.9, 40.9), (-55.3, 38.8),
             (-55.9, 38.1), (-55.8, 36.9), (-58.3, 36.6), (-56.9, 19.1), (-49.3, 19.8)]
    studios = [(63.9, -11.4), (56.0, -12.1), (55.2, -28.8), (24.7, -31.6), (23.7, -21.6), (23.0, -21.4), (22.3, -17.8),
               (19.1, -18.0), (17.4, -18.2), (17.9, -22.0), (7.4, -23.3), (8.3, -32.6), (14.4, -32.1), (14.7, -42.2),
               (62.8, -37.2)]

    p = []
    # Saarinen: the low stone galleries round the courtyard, one height; the east entrance canopy lower.
    p.append(part(ring(saarinen), 0, 7.5))
    p.append(part(box(5.5, 11.5, -1.2, 5.5), 0, 4.5))
    # The studios east of the entrance, low.
    p.append(part(ring(studios), 0, 5.0))
    # Pei: the concrete wing closing the court on the south, its halls a little above Saarinen's galleries.
    p.append(part(ring(pei), 0, 9.5))
    # The butterfly roof over the upper sculpture gallery: a glazed lantern between two raised concrete wings.
    p.append(part(box(-37.0, -24.0, -45.0, -31.0), 9.5, 11.0))
    p.append(part(box(-38.5, -36.0, -46.0, -30.0), 9.5, 12.5))
    p.append(part(box(-25.0, -22.5, -46.0, -30.0), 9.5, 12.5))
    # Meier: the white pavilion toward Grand Avenue; a low link where it meets Saarinen's north wing.
    p.append(part(ring(meier), 0, 10.5))
    p.append(part(box(-56.5, -44.5, 12.5, 19.5), 0, 5.5))
    # Its curved-top white volume on the east side and the grey granite block that rises out of the middle.
    p.append(part(box(-35.0, -30.5, 35.5, 47.0), 10.5, 12.5, 2.0, 'round'))
    p.append(part(box(-53.0, -42.0, 31.0, 43.0), 10.5, 15.0))
    # Meier's two small white pieces at the southwest, where all three buildings meet.
    p.append(part(box(-63.0, -56.5, -16.5, -3.5), 0, 9.0))
    p.append(part(box(-51.0, -42.5, -14.5, -3.5), 0, 9.0))

    o = [ring(saarinen), ring(pei), ring(meier), ring(studios)]
    # Its mark: the Meier pavilion, the granite block over the white volumes, beside Saarinen's long low wing.
    mark = ['...###.....',
            '...###.....',
            '.#######...',
            '.#.#.#.#...',
            '.#######...',
            '.#######...',
            '.##########',
            '.#..#..#..#',
            '###########']
    # The Meier pavilion and the Saarinen north wing are seen from Grand Avenue: the camera looks south-east.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
