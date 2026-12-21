"""Slovak National Gallery, Rázusovo nábrežie 2 and Námestie Ľudovíta Štúra 4, Bratislava: the Water Barracks (Vodné
kasárne, G. B. Martinelli and F. A. Hillebrandt, 1759 to 1763), Vladimír Dedeček's bridging building over its court
(premostenie, 1969 to 1977, with the tall block on Riečna behind it; reconstructed and reopened in 2022) and the
Esterházy Palace next door on the east.

The barracks were a square of four wings round a court; the wing on the Danube was pulled down in 1940 to 1941 for the
embankment, and Dedeček closed the open side with a long block raised over the court and the ends of the two side wings,
carried on stone-clad cores, its underside stepping down in dark bands to a glazed entrance hall at street level.
Sources: Slovak Wikipedia (dates, the lost front wing, the three-storey front); OpenStreetMap, which maps the barracks
(three storeys), the bridging block (four storeys from the first), the seven-storey block on Riečna and the palace
(four storeys), all with good outlines; and photographs on Wikimedia Commons: "SNG20250403 092013.jpg" (from the
south-east, the bridge beside the palace front), "SNG20250403 092239.jpg" (the palace front), "Slovenská národná
galéria.jpg" (from the west along the embankment), "Hotel Devin, Slovak National Gallery, street, Razusovo Nabrezie
- panoramio.jpg" and "SNG, zadní část (001).jpg" (the white stepped block on Riečna).

Published: the plan (OpenStreetMap outlines, the bridge 74 m by 22.5 m, the barracks 74 m by 62 m), storey counts.
Estimated from the photographs, scaled on the palace cornice (taken at 19 m): the bridge's top 22 m (three gallery
storeys), its solid face from 15 m, the soffit steps at 11.5 and 8 m, the glazed hall 6 m; the barracks' eaves 11.5 m
and ridges 16.5 m; the palace roof to 23 m; the Riečna block 23 m (seven storeys).

`along` runs east (bearing 86.7) with the river front of the bridge; `out` runs south, towards the Danube, so the
bridge's front is out = 0 and the barracks' north wing at out = -53 to -68. The origin is the bridge's south-west
corner. The pin stands on the bridge, over the entrance.
"""

EAVES = 11.5      # barracks eaves, meeting the bridge's soffit
RIDGE = 16.5
TOP = 22.0        # the bridge's roof


def draw(h):
    s = h.site(86.69, 48.1399255, 17.1081769)
    part = h.part
    barracks = s.ring([
        (35.7, -66.3), (67.8, -68.2), (70.6, -68.1), (72.0, -43.0), (74.1, -6.0), (61.8, -6.5), (62.2, -9.1),
        (57.3, -10.0), (58.7, -19.0), (58.5, -22.3), (56.6, -55.0), (36.0, -53.8), (36.7, -50.8), (35.7, -49.9),
        (34.1, -49.2), (32.9, -49.0), (30.3, -50.1), (30.7, -53.5), (10.3, -52.3), (11.9, -22.5), (12.2, -16.3),
        (11.1, -10.1), (7.7, -10.0), (8.2, -6.9), (-0.1, -6.9), (-0.8, -18.4), (-1.4, -29.4), (-3.4, -64.1)])
    bridge = s.ring([
        (11.9, -22.5), (58.5, -22.3), (58.7, -19.0), (57.3, -10.0), (62.2, -9.1), (61.8, -6.5), (74.1, -6.0),
        (74.3, 0.0), (0.0, 0.0), (-0.1, -6.9), (8.2, -6.9), (7.7, -10.0), (11.1, -10.1), (12.2, -16.3)])
    riecna = s.ring([
        (35.7, -66.3), (-3.4, -64.1), (-1.4, -29.4), (-18.9, -29.0), (-22.9, -28.6), (-31.0, -27.9), (-31.0, -67.5),
        (-40.9, -67.4), (-40.5, -86.3), (-0.0, -86.0), (-0.1, -98.3), (21.2, -98.8), (20.9, -90.8), (22.4, -83.1),
        (23.8, -75.2), (36.1, -75.9)])
    palace = s.ring([(100.2, -37.6), (99.5, -34.5), (96.6, -20.4), (93.9, -6.9), (74.1, -6.0), (72.0, -43.0)])
    whole = s.ring([
        (-31.0, -27.9), (-1.4, -29.4), (-0.1, -6.9), (0.0, 0.0), (74.3, 0.0), (74.1, -6.0), (93.9, -6.9),
        (96.6, -20.4), (100.2, -37.6), (72.0, -43.0), (70.6, -68.1), (36.1, -75.9), (23.8, -75.2), (20.9, -90.8),
        (21.2, -98.8), (-0.1, -98.3), (0.0, -86.0), (-40.5, -86.3), (-40.9, -67.4), (-31.0, -67.5)])
    p = []
    # The Water Barracks: three wings round the court, under pitched roofs north of the bridge.
    p.append(part(barracks, 0, EAVES))
    for a0, a1, o0, o1 in ((-2.5, 11.0, -65.5, -22.5), (-3.0, 70.5, -67.5, -53.5), (57.5, 72.5, -55.0, -22.5)):
        p.append(part(s.box(a0, a1, o0, o1), EAVES, RIDGE, RIDGE - EAVES, 'gabled'))
    # Dedeček's bridge: the solid upper block, and its underside stepping down over the old court.
    p.append(part(bridge, 15.0, TOP))
    p.append(part(s.box(0.0, 74.2, -22.4, -3.0), EAVES, 15.0))
    p.append(part(s.box(11.5, 57.5, -22.3, -11.0), 8.0, EAVES))
    # The stone-clad cores that carry it, and the glazed entrance hall between them.
    for a0, a1 in ((14.0, 20.0), (49.5, 55.5)):
        p.append(part(s.box(a0, a1, -20.0, -12.0), 0, 8.0))
    p.append(part(s.box(11.5, 57.5, -22.0, -9.0), 0, 6.0))
    # The seven-storey block on Riečna, west and north of the barracks.
    p.append(part(riecna, 0, 23.0))
    # The Esterházy Palace, four storeys under a hipped roof.
    p.append(part(palace, 0, 23.0, 4.0, 'hipped'))
    g = ['...........',
         '###########',
         '###########',
         '.#########.',
         '..#######..',
         '##.#...#.##',
         '##.#...#.##',
         '##.#####.##',
         '###########']
    return {'o': [whole], 'p': p, 'v': 340, 'g': g}
