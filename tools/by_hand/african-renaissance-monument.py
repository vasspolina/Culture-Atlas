"""African Renaissance Monument, Dakar (Pierre Goudiaby Atepa, architect; cast and built by North Korea's Mansudae
Overseas Projects; inaugurated 3 April 2010).

A bronze group about 49 m high (published figures range from 49 to 52 m; OpenStreetMap tags 60 m, which takes in the
rock), standing on the eastern of the two Mamelles hills: a man rising from a rock with a child held up on his arm, the
child pointing ahead, and a woman leaning back behind him with one arm swept out behind her. The rock holds the
exhibition rooms of the base; a lift climbs to the man's head. The group stands in the middle of a round plaza about
60 m across, reached from the north by a long straight stair of about 198 steps.

Sources: the English and French Wikipedia articles (height; the family looks north-west, out to sea), publicdelivery.org
(49 m, about 198 steps, the lift to the head); OpenStreetMap ways 1417550130 (the statue's footprint, about 43 m by
17 m), 164457299 (the plaza ring) and 164416954 (the stair); Esri World Imagery (the sunburst plaza, the statue's long
axis lying west-north-west, the stair in eight flights); Wikimedia Commons photographs: "The African Renaissance
Monument.jpg" (side view from the north, the man at the front end, the woman trailing over the long rock), "Monument
renaissance.jpg" (from the top of the stair), "SN-dakar-renaiss-monum-03.jpg" (from the north-east, the stair running
off to the right), "Au pieds du monument..." (looking down the stair). Published: the overall height (about 49 to 52 m),
the step count. Estimated from the side view, scaled to a 52 m top at the child's head: the man's head at about 47 m,
shoulders 39 m, waist 27 m, the rock under him to about 21 m in four narrowing steps, the rock slab beside him to
24 m; the woman's head at about 40 m, her trailing foot near 5 m; the low base 5 m. The figures are blocks stacked and stepped back to follow the
lean of the bodies. The hill itself is not drawn: the plaza is a 1 m disc and the stair a run of low slabs falling away
to the north.

`along` runs along the statue's long axis toward the way the family looks (west-north-west, bearing 282), from the pin
at the middle of the footprint; `out` runs square to it, to the north, toward the stair. The man stands at the front
end (along about 0 to 21), the woman over the rear (along -22 to -3).
"""


def draw(h):
    s = h.site(282)
    part = h.part
    p = []
    # The plaza: the round sunburst terrace on the hilltop, as OpenStreetMap outlines it.
    plaza = [(-17.4952249, 14.7222213), (-17.4951732, 14.722319), (-17.4950892, 14.7223859), (-17.4950243, 14.7224047),
             (-17.4949508, 14.7224158), (-17.4948438, 14.7223839), (-17.4947913, 14.7223428), (-17.494733, 14.7222735),
             (-17.4947073, 14.7222274), (-17.4946883, 14.7221519), (-17.4947114, 14.7220243), (-17.4947645, 14.7219548),
             (-17.4948453, 14.7218976), (-17.4948936, 14.7218825), (-17.4949847, 14.7218789), (-17.4950368, 14.721891),
             (-17.4951132, 14.7219254), (-17.4951634, 14.7219581), (-17.4952002, 14.722014), (-17.4952426, 14.7221285)]
    plaza = [list(q) for q in plaza]
    p.append(part([*plaza, plaza[0]], 0, 1.0))
    # The stair: eight flights down the north side of the hill, each lower than the last.
    st = h.site(344, 14.7224047, -17.4950243)
    for i in range(8):
        p.append(part(st.box(i * 12.6, i * 12.6 + 11.6, -6.5, 6.5), 0, round(0.9 - i * 0.1, 2)))
    # The base: the long rock that holds the exhibition rooms, on OpenStreetMap's footprint of the statue.
    base = s.ring([(-14.1, 7.2), (-18.3, 4.7), (-20.5, 1.2), (-22.0, -1.7), (-21.4, -5.8), (-18.4, -7.2), (18.3, -4.6),
                   (21.5, 0.2), (19.6, 7.1), (15.8, 9.2), (7.4, 10.4), (-4.5, 9.3)])
    p.append(part(base, 1.0, 5.0))
    # The rock the man rises from, in two steps, and the tall slab of rock at his side.
    p.append(part(s.box(-8, 20, -5.0, 9.0), 5.0, 9.0))
    p.append(part(s.box(-3, 18, -4.0, 8.0), 9.0, 14.0))
    p.append(part(s.box(1, 15, -3.0, 6.5), 14.0, 18.0))
    p.append(part(s.box(3, 12, -2.0, 5.5), 18.0, 21.0))
    p.append(part(s.box(14, 21, -4.0, 0.5), 5.0, 18.0))
    p.append(part(s.box(15, 20, -3.5, 0.0), 18.0, 24.0, 2.0, 'gabled'))
    # The man: the forward leg on the rock, hips and drape, torso widening to the shoulders, neck and capped head.
    p.append(part(s.box(11, 16.5, 2.0, 5.5), 10.0, 22.0))
    p.append(part(s.box(2, 12, -1.0, 6.0), 21.0, 27.0))
    p.append(part(s.box(1.5, 11, -1.5, 6.5), 27.0, 33.0))
    p.append(part(s.box(0.5, 12, -2.5, 7.5), 33.0, 39.0))
    p.append(part(s.box(4.5, 8.0, 0.8, 4.2), 39.0, 42.0))
    p.append(part(s.box(3.5, 8.5, 0.3, 4.7), 42.0, 47.5, 1.2, 'hipped'))
    # His raised arm, reaching forward from the shoulder to the elbow, with the child sitting on it.
    p.append(part(s.box(10, 16, 3.5, 7.0), 37.0, 42.0))
    p.append(part(s.box(15, 21, 3.5, 7.0), 40.0, 45.0))
    p.append(part(s.box(12, 17, 3.0, 6.5), 44.0, 49.5))
    p.append(part(s.circle(14.5, 4.8, 1.6, 12), 49.5, 52.0, 1.6, 'dome'))
    # The child's arm, pointing ahead out to sea.
    p.append(part(s.box(16.5, 23, 4.0, 5.5), 50.0, 51.3))
    # His other arm round the woman's waist.
    p.append(part(s.box(-5, 2, -2.0, 1.0), 25.0, 31.0))
    # The woman, leaning back: her trailing leg low over the rear of the rock, rising through hips and body to her head.
    p.append(part(s.box(-22, -15, -0.5, 2.5), 5.0, 11.0))
    p.append(part(s.box(-18.5, -11.5, -1.0, 3.0), 11.0, 18.0))
    p.append(part(s.box(-15, -7, -2.0, 3.5), 18.0, 25.0))
    p.append(part(s.box(-12.5, -6, -1.5, 3.0), 25.0, 31.0))
    p.append(part(s.box(-11, -4, -2.0, 3.5), 31.0, 36.0))
    p.append(part(s.box(-9.5, -5.5, -0.5, 2.5), 36.0, 40.5, 1.2, 'hipped'))
    p.append(part(s.box(-12.5, -9.5, 0.0, 2.0), 37.5, 39.5))
    # Her arm swept out behind her, falling away from the shoulder.
    p.append(part(s.box(-20, -11, -2.5, -0.5), 29.0, 32.0))
    p.append(part(s.box(-28, -20, -2.5, -0.5), 24.5, 27.5))
    # Its mark on the map: the family as seen from the side, the woman trailing behind, the child held high.
    mark = ['........#..',
            '.......###.',
            '.....#..#..',
            '..#..####..',
            '.###.###...',
            '#..#####...',
            '...####.##.',
            '..#######..',
            '.##.######.',
            '###########']
    # Seen from the north, from the side of the stair, as in the side photograph: the camera looks south-south-west,
    # the family facing to the right.
    return {'o': [[*plaza, plaza[0]]], 'p': p, 'v': 192, 'g': mark}
