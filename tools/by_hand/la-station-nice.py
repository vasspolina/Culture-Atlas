"""La Station, Nice: the former municipal abattoirs of Nice, now Le 109 (built 1957 to 1967; architect not found).

La Station is an organisation, an artist-run space in the Halle sud of Le 109 since 2009 (about 1,000 m2, per its
own listings). Its record's pin (43.7225, 7.2842) lies some 570 m north of the site, in the streets by the Hopital
Pasteur; Le 109 itself stands at 89 route de Turin, 43.7174, 7.2841 (OpenStreetMap node "Le 109"). This draws the
building the space sits in: the long abattoir hall that runs beside the route de Turin, with the lower halls joined
to its west side (OpenStreetMap way 142352880). The press describes it as built in 1962, about a hundred metres long,
two storeys, red tiled; OpenStreetMap measures it 177 m and gives it one height of 11 m. The separate buildings of the
site (the saw-tooth hall to the north-west, the tiled hall to the south-west, the tent of the Table Ronde) are left
out; which of the halls is the "Halle sud" is not published on any page found.

Sources: the OpenStreetMap outline (kept as it is mapped) and Esri World Imagery at zoom 19, read in this frame
for the roofs: one tiled gable the whole length of the east side; a second tiled gable beside its north half; a lower
hipped tiled roof beside its south end; three pale gabled roofs running east to west across the south block, with a
flat roof and plant south of them; dark flat-roofed blocks between. No street photograph was found. Every height is
estimated, from the mapped 11 m, "two storeys" and the shadows in the aerial view: eaves 8 m, ridge 11 m on the long
hall; the other roofs lower.

`along` runs north by 8 degrees east, up the east side of the long hall from its south-east corner (along = 0) to its
north end (along = 177); `out` runs square to it, positive to the east (the route de Turin side), negative to the
west, toward the Paillon.
"""


def draw(h):
    s = h.site(8, 43.716453, 7.284021)
    part, box = h.part, s.box
    # The mapped outline (OpenStreetMap way 142352880), in this frame.
    outline = s.ring([(177.2, 2.3), (177.0, -19.6), (169.5, -19.8), (169.5, -32.3), (169.6, -33.2), (148.8, -33.3),
                      (148.7, -36.0), (145.7, -36.0), (145.5, -34.2), (145.6, -33.1), (84.5, -33.2), (84.1, -24.0),
                      (81.3, -23.9), (81.1, -22.6), (80.1, -22.5), (79.9, -19.4), (77.8, -19.3), (77.9, -18.7),
                      (69.0, -18.9), (68.9, -19.6), (64.3, -19.8), (63.6, -39.2), (48.3, -39.4), (48.2, -31.4),
                      (46.7, -31.4), (46.7, -27.0), (43.8, -27.0), (43.6, -48.8), (-0.1, -49.1), (-0.3, -34.2),
                      (-0.1, -26.9), (-3.9, -26.8), (-3.8, -17.3), (-0.1, -17.3), (0.0, 0.0), (168.6, -0.1),
                      (168.9, 2.3)])
    p = []
    # The long hall on the route de Turin: one tiled gable the whole 177 m.
    p.append(part(box(0, 177, -16, 0), 0, 11.0, 3.0, 'gabled'))
    p.append(part(box(168.9, 177, 0, 2.3), 0, 8.0))
    p.append(part(box(169.5, 177, -19.6, -16), 0, 8.0))
    # Its north half is doubled: a second tiled gable to the west, behind a low strip between the two.
    p.append(part(box(84.5, 169.5, -19, -16), 0, 7.5))
    p.append(part(box(107, 169.5, -33.2, -19), 0, 10.5, 2.8, 'gabled'))
    p.append(part(box(145.6, 148.8, -36, -33.2), 0, 4.0))
    # Low flat blocks below the north-west hall, and the notches of the court with the tent.
    p.append(part(box(84.5, 107, -33.2, -19), 0, 7.0))
    p.append(part(box(64.3, 84.5, -19.6, -16), 0, 7.0))
    p.append(part(box(77.9, 84.3, -24, -19.6), 0, 5.0))
    # The dark flat-roofed block in the middle, and the link south of it.
    p.append(part(box(48.3, 64.0, -39.3, -16), 0, 10.0))
    p.append(part(box(43.7, 48.3, -29, -16), 0, 8.0))
    # The south end: a lower hipped tiled roof beside the long hall ...
    p.append(part(box(2, 48, -20, -12), 0, 9.0, 2.0, 'hipped'))
    # ... three pale gabled roofs running east to west across the south block ...
    for a0, a1 in ((18, 26.7), (26.7, 35.3), (35.3, 43.7)):
        p.append(part(box(a0, a1, -49, -20), 0, 10.0, 2.2, 'gabled'))
    # ... and the flat roof south of them, with the small entrance block at the south-west corner.
    p.append(part(box(0, 18, -49, -20), 0, 8.5))
    p.append(part(box(-3.9, 0, -26.8, -17.3), 0, 4.0))
    # Its mark: the long, low, two-storey hall under its tiled roof, as seen from the route de Turin.
    mark = ['...........',
            '...........',
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the route de Turin, looking west-north-west at the long east side.
    return {'o': [outline], 'p': p, 'v': 278, 'g': mark}
