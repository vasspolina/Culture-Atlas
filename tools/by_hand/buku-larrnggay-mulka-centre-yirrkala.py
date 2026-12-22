"""Buku-Larrnggay Mulka Centre, 138 Tuffin Road, Yirrkala (old Mission health centre, art centre from 1976; museum
1988; gallery wing and print studio 1996; The Mulka Project 2007; workshop and covered outdoor area 2019).

No architect or dimensions are published. Sources: the centre's own photograph of its front at dusk (yirrkala.com,
"Buku_Larrnggy_Mulka_facade"), which shows a single-storey complex under corrugated roofs: a low wing to the left,
the entrance with its steps and flagpole in the middle, and on the right a long verandahed wing ending in a gable;
the Wikipedia article's coordinates (12.25027 S, 136.89142 E), which fall on the roofs; and satellite imagery
(Google, about 0.3 m a pixel), from which every plan position here was measured. OpenStreetMap has the northern half
only, as "Yirrkala Gallery" (a Microsoft footprint). All heights are estimates for a raised single storey: eaves
about 3.5 to 4 m, ridges about 6 to 6.5 m. The separate solar-roofed block about 8 m south-west of the long wing's end
is left out, as nothing shows it belongs to the centre.

`along` runs up the complex to the north-north-east (bearing 27), from the Wikipedia point; `out` runs to its right,
away from the open ground on the west side where the entrance faces. The northern cluster lies at along -27 to 15, the
square entrance block at along -40 to -27, the long gabled wing at along -85 to -41.
"""


def draw(h):
    s = h.site(27, -12.25027, 136.89142)
    part = h.part
    p = []
    # The northern cluster: two white roofs carrying solar panels on the west, a third at the north end.
    p.append(part(s.box(-6, 5, -10.5, -2), 0, 4.8, 1.0, 'gabled'))
    p.append(part(s.box(-3, 8.5, -2, 6.5), 0, 5.0, 1.0, 'gabled'))
    p.append(part(s.box(-20, -6, -8, 3), 0, 4.8, 1.0, 'gabled'))
    # Between them and the long panelled roof: lower roofs.
    p.append(part(s.ring([(-6, -2), (-3, -2), (-3, 6.5), (-26, 11.5), (-26, 3), (-20, 3), (-20, -2)]), 0, 4.0))
    # The long, narrow panelled roof that runs down the east side, a little askew to the rest.
    p.append(part(s.ring([(15.4, 6.5), (15.4, 10.5), (-26.3, 15.5), (-26.3, 11.5)]), 0, 6.0, 1.6, 'gabled'))
    # East of it, the low roof over the workshop and covered outdoor space, widening to the south.
    p.append(part(s.ring([(13, 10.4), (10, 15.3), (-26.2, 26.6), (-26.3, 15.5)]), 0, 3.8, 0.6, 'skillion'))
    # The square entrance block, under a white hipped roof, with the dark sloping glazed strip along its south side.
    p.append(part(s.box(-40, -27.4, 11.8, 27.2), 0, 6.5, 2.5, 'hipped'))
    p.append(part(s.box(-44, -40, 12.2, 26), 0, 3.4, 0.8, 'skillion'))
    # The long gallery wing: one gabled roof running south, its gable end the right of the photograph.
    p.append(part(s.box(-85, -40, 27.5, 37.8), 0, 6.3, 2.6, 'gabled'))
    # The verandah along its west side.
    p.append(part(s.box(-85, -44, 25.5, 27.5), 0, 3.2))
    ring = [(15.4, 6.5), (13, 10.4), (10, 15.3), (-26.2, 26.6), (-27.4, 27.2), (-40, 27.2), (-40, 37.8), (-85, 37.8),
            (-85, 25.5), (-44, 25.5), (-44, 12.2), (-26.3, 11.5), (-26, 3), (-20, 3), (-20, -8), (-6, -8), (-6, -10.5),
            (5, -10.5), (5, -2), (8.5, -2), (8.5, 6.5)]
    o = s.ring(ring)
    # The front as the photograph shows it: the low wing, the entrance, the long wing's tall gable on the right.
    mark = ['........#..',
            '.......###.',
            '..#...#####',
            '.###.######',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the open ground to the west, as in the photograph: the camera looks east-south-east.
    return {'o': [o], 'p': p, 'v': 117, 'g': mark}
