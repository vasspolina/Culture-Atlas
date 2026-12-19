"""Akureyri Art Museum (Listasafnið á Akureyri), Kaupvangsstræti 8-12, Listagil, Akureyri.

The museum fills the former KEA dairy (Mjólkursamlag KEA, a functionalist block of the late 1930s to 1949 on the
north-west side of Kaupvangsstræti, which climbs the gully south-west from the harbour) and, since 2018, the dairy's old
boiler house Ketilhús at its north-east end. Kurt og Pí architects rebuilt it in 2017-18 (reopened 25 August 2018): a
new exhibition hall in dark render between the dairy and Ketilhús, a new entrance under a concrete canopy, a café, and
an enclosed walk to Ketilhús.

Sources: OpenStreetMap way 707030896 (the museum's outline: the dairy, way 423880183, and Ketilhús, way 423880210, with
the link between them); the 2010 photograph on Wikimedia Commons "Akureyri (4796166410).jpg" (the corner stair tower
with its glazed strip and the three-storey street front); Hönnunarmiðstöð's photographs of the 2018 work (the dark hall
seen square from the street, the white dairy bay with its set-back top floor of round windows on the left, Ketilhús's
gable on the right); Myndlistarmiðstöð's photographs of Listagil (looking up the street past the hall and the tower)
and of Ketilhús's gable front; Esri and Google aerial views (roof plan; their offsets disagree by several metres, so
positions are taken from the OSM outline, which fits Ketilhús on both).

No heights are published. All are estimates from storey counts and the photographs: the dairy front 12.5 m (a tall
ground floor and two floors of tall windows), the stair tower one storey above it to 16 m (the glass lantern on it in
2010 is gone in the post-2018 photographs, so it is left out), the set-back top floor 15 m, the 2018 hall 10 m to the
dairy's eaves line, Ketilhús 11.8 m to the eaves with a low gable to 13.4 m (scaled from its 13.6 m wide front). The
depth of the 2018 hall (out -2) is read from the Google aerial; OSM still shows the narrower link from before 2018.

`along` runs north-east down Kaupvangsstræti (bearing 52.5), from the dairy's upper end towards Ketilhús; `out` runs
square to it towards the street (south-east). The dairy's street front stands at out = 16, the 2018 hall's and the
white bay's at out = 7.3, Ketilhús's gable at out = 9.3.
"""


def draw(h):
    s = h.site(52.5, 65.680442, -18.091995)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The dairy: the three-storey street block, and the wing behind it that runs north-east along the gully side.
    box(-28.0, -3.0, 3.0, 16.0, 0, 12.5)
    box(-12.0, 11.9, -7.2, 7.3, 0, 12.0)
    box(-3.0, 1.6, 7.3, 10.6, 0, 11.5)
    # The low annex at the upper end.
    box(-39.6, -28.0, 0.8, 9.8, 0, 7.0)
    # The stair tower on the corner, its glazed strip turned down the street, a storey above the roof, with a thin cap.
    box(-8.0, -3.0, 10.6, 16.3, 0, 15.4)
    box(-8.6, -2.4, 10.0, 16.9, 15.4, 16.0)
    # The set-back top floor with round windows, behind its terrace, over the white bay.
    box(-3.0, 11.9, -7.2, 2.5, 12.0, 15.0)
    # The 2018 hall in dark render, between the dairy and Ketilhús, with its concrete café front and the entrance canopy.
    box(11.9, 26.0, -2.0, 7.3, 0, 10.0)
    box(4.0, 12.5, 7.3, 9.5, 3.1, 3.7)
    # Ketilhús, the old boiler house: three tall storeys under a low gable whose end faces the street.
    box(26.0, 39.6, -8.3, 9.3, 0, 13.4, 1.6, 'gabled')

    # The ground the museum covers, as OpenStreetMap outlines it, with the 2018 hall's depth.
    outline = [(-39.6, 0.8), (-39.6, 9.8), (-28.0, 9.8), (-28.0, 16.0), (-3.0, 16.0), (-3.0, 10.6), (1.6, 10.6),
               (1.6, 7.3), (26.0, 7.3), (26.0, 9.3), (39.6, 9.3), (39.6, -8.3), (26.0, -8.3), (26.0, -2.0),
               (11.9, -2.0), (11.9, -7.2), (-12.0, -7.2), (-12.0, 3.0), (-28.0, 3.0), (-28.0, 0.8)]
    o = s.ring(outline)
    # Its mark: the corner tower with its cap and glazed strip, against the long block and its tall windows.
    mark = ['...###.....',
            '..#####....',
            '...#.#.....',
            '...#.#.....',
            '...#.######',
            '...#.#....#',
            '.###.#.#.##',
            '#..#.#....#',
            '#.##.#.#.##',
            '#..#.#....#',
            '###########']
    # Seen from down the street, as in the photographs: the street front and the tower's glazed side to the camera.
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
