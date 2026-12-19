"""Kunstverein in Hamburg, Klosterwall 23: the southern part of the old market hall (Markthalle) of the Großmarkt on
the Kunstmeile, between the Hauptbahnhof and the Deichtorhallen. Converted to exhibition rooms by Störmer und Partner
with Floder & Simons; the Kunstverein moved in in 1993 (from the small Deichtorhalle) and shares the building with the
Freie Akademie der Künste. The Kunstverein's 1,000 m² daylight hall is on the upper floor under the barrel vault.

Sources: the German Wikipedia article (the southern annex of the Markthalle; the 1,000 m² upper hall, the only
published figure), Wikimedia Commons photographs "Markthalle_Hamburg,_Südteil,_Kunstverein_Hamburg,_Freie_Akadamie_der_
Künste-9114.jpg" (from the south, from above: the barrel-vaulted hall with its glazed segmental-arch gable over two
storeys of steel windows in brick; to its right a lower block, now hung with a billboard, the low vaulted halls behind
it, and a silver cylinder) and "Der_Kunstverein_in_Hamburg-Klostertor.jpg" (the long west front on Klosterwall: two
bands of glazing, the barrel roof springing from the wall top), and a vertical aerial view (Google, zoom 19-20): one
long barrel running north-south along the street, three low vaults running east-west on its east side, a flat strip
north of them and a flat block to the south. The outline is OpenStreetMap's way 33041665 ("Markthalle-Süd"), which
matches the aerial view; its north wall is shared with the northern Markthalle (way 33041700, the concert hall and
Kunsthaus Hamburg, with the copper-roofed brick tower), which is not drawn here. Heights are estimates read from the
photographs: the barrel's walls about 13 m and its crown about 17.5 m (the gable about as high as it is wide, 16 m);
the side vaults about 11.5 m to 14 m; the block to the south about 10.5 m; the cylinder about 15 m.

`along` runs north (9.5 degrees east of north) along the hall's west wall on Klosterwall from its south-west corner,
`out` runs east, square to it.
"""


def draw(h):
    s = h.site(9.5, 53.5483693, 10.006448)     # the hall's south-west corner (OpenStreetMap node)
    part = h.part
    p = []

    # The main hall: two storeys of glazing in brick, under one barrel vault running the length of the street front;
    # the south gable is a glazed segmental arch.
    p.append(part(s.box(0, 39.3, 0, 16.1), 0, 17.5, 4.5, 'round'))

    # The three low halls on the east side, each under a shallow vault running east-west.
    for a0, a1 in ((6.8, 14.7), (14.7, 22.7), (22.7, 30.6)):
        p.append(part(s.box(a0, a1, 16.1, 26.9), 0, 14.0, 2.5, 'round'))
    # The flat-roofed strip between the vaults and the northern Markthalle.
    p.append(part(s.box(30.6, 39.3, 16.1, 26.7), 0, 9.0))
    # The flat block at the south-east corner, stepping forward of the gable (the billboard wall).
    p.append(part(s.ring([(0.3, 16.1), (-2.3, 16.2), (-2.3, 15.5), (-4.3, 15.7), (-3.8, 27.4), (6.8, 27.1),
                          (6.8, 16.1)]), 0, 10.5))
    # The silver cylinder on the east side, with its straight back.
    p.append(part(s.circle(17.2, 34.2, 3.0, 24), 0, 15.0))
    p.append(part(s.box(17.2, 24.0, 31.2, 37.2), 0, 15.0))

    outline = s.ring([(40.7, 26.6), (39.2, 26.6), (39.2, -0.1), (0.0, 0.0), (0.3, 16.1), (-2.3, 16.2), (-2.3, 15.5),
                      (-4.3, 15.7), (-3.8, 27.4), (18.7, 26.7), (19.2, 31.6), (16.2, 31.9), (14.4, 34.2), (14.5, 35.7),
                      (16.2, 37.1), (21.7, 36.5), (21.5, 35.4), (22.7, 35.3), (22.7, 35.8), (24.7, 35.6), (24.0, 29.5),
                      (21.6, 29.7), (21.3, 27.1)])
    # The mark: the south gable, a glazed segmental arch over two bands of windows.
    mark = ['...#####...',
            '.##.#.#.##.',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south-west, from the corner of Klosterwall: the arched gable and the long street front.
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
