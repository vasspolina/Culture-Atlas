"""Musee National du Moudjahid, under the Maqam Echahid, El Madania, Algiers (memorial and museum built by Lavalin to a
design from the Fine Arts Institute of Algiers under Bachir Yelles, 15 November 1981 to 5 July 1982).

The museum has no building above ground of its own: it fills the raised esplanade on which the Martyrs' Memorial stands
(Lonely Planet: directly beneath the monument; its lower floor is the domed sanctuary with the eternal flame), and its
two entrances open in the south face of that esplanade, either side of the grand stair (OpenStreetMap nodes "Entrance
to the Martyr's National Museum"; the dark porch at the foot of the stair in "Memorial du martyr (Alger) 02.JPG",
Wikimedia Commons). So the record's building is drawn as the esplanade that holds the museum with the memorial that
rises from its roof, the form by which the place is known. The OpenStreetMap way tagged "Musee du Moudjahid" 90 m to
the south-east is a small separate block and is not used.

Sources: the French Wikipedia article (92 m high; the three palms meet at mid-height, 47 m; on them a turret 10 m
across and 25 m high under a 6 m dome); photographs from the south stair and from the south-west (Commons, "Memorial du
martyr (Alger) 02.JPG", "Alger Memorial-du-Martyr 1.jpg"); Esri satellite imagery; OpenStreetMap's outlines of the
esplanade (way 370342095, a circle 43 m in radius, used as `o`) and of the monument (way 1271711154, three lobes whose
tips lie 41 m from the centre, at bearings 349, 109 and 229). The profile of each palm (its outer and inner radius
at each height) is measured on the photograph from the south, where the south-east palm stands side-on, scaled by the
92 m height; the widths of the palms are read from the lobes of the mapped outline. Estimated: the esplanade's height
above the streets round it (7 m, from the stair), the palms' widths and the turret's place (from 47 m up).

The frame is set at the centre of the esplanade with `along` running north and `out` east; each palm is laid out by
its radius from the centre and its offset square to it. The record's pin lies on the monument, 14 m north of the centre.
"""
import math


def draw(h):
    s = h.site(0, 36.745705, 3.069733)
    part = h.part
    base = 7.0                    # the esplanade: the museum below it, the monument on it
    p = []
    # The esplanade, as OpenStreetMap outlines it.
    ring = [[3.069569, 36.745338], [3.069506, 36.74536], [3.069479, 36.745373], [3.069447, 36.745389], [3.069395, 36.745424],
            [3.069349, 36.745465], [3.06931, 36.745511], [3.069281, 36.745561], [3.06926, 36.745613], [3.069249, 36.745668],
            [3.069247, 36.745723], [3.069255, 36.745778], [3.069273, 36.745831], [3.0693, 36.745881], [3.069335, 36.745929],
            [3.069379, 36.745971], [3.06943, 36.746009], [3.069486, 36.74604], [3.069548, 36.746064], [3.069613, 36.746082],
            [3.069681, 36.746091], [3.069749, 36.746093], [3.069818, 36.746087], [3.069885, 36.746074], [3.069948, 36.746053],
            [3.070007, 36.746025], [3.07007, 36.745982], [3.070116, 36.745942], [3.07016, 36.745888], [3.070192, 36.745828],
            [3.070212, 36.745765], [3.070218, 36.745701], [3.07021, 36.745636], [3.070189, 36.745573], [3.070156, 36.745514],
            [3.07011, 36.74546], [3.070054, 36.745413], [3.069989, 36.745374], [3.069917, 36.745345], [3.06984, 36.745325],
            [3.069772, 36.745317], [3.069703, 36.745316], [3.069635, 36.745323], [3.069569, 36.745338]]
    p.append(part(ring, 0, base))

    def palm_section(bearing, r0, r1, half):
        """A slice of one palm: from radius r0 to r1 along its bearing, `half` to either side, narrowing at the inner end."""
        b = math.radians(bearing)
        def at(r, t):
            return (r * math.cos(b) - t * math.sin(b), r * math.sin(b) + t * math.cos(b))
        inner = min(half, max(1.5, r0 * 0.75))
        return s.ring([at(r0, -inner), at(r1, -half), at(r1, half), at(r0, inner)])

    # Each palm's profile above the esplanade: (height, inner radius, outer radius, half width). The feet stand 41 m out;
    # the undersides sweep in to meet at 47 m; above, the three stand upright round the turret.
    profile = [(0, 27.0, 40.5, 3.5), (4, 25.0, 37.0, 4.0), (6, 24.0, 35.5, 4.5), (8, 18.0, 33.5, 5.0), (11, 13.0, 31.0, 6.0),
               (14, 11.5, 29.0, 7.0), (18.5, 9.4, 26.5, 8.5), (26, 6.3, 22.0, 10.0), (34, 4.4, 18.6, 9.5), (40, 3.6, 16.0, 8.5),
               (47, 3.0, 14.0, 7.0), (49, 5.2, 13.0, 5.5), (64, 5.2, 10.5, 4.2), (92, 5.2, 9.4, 3.5)]

    def at_height(z):
        for (z0, *a), (z1, *b) in zip(profile, profile[1:]):
            if z0 <= z <= z1:
                f = (z - z0) / (z1 - z0)
                return [x + (y - x) * f for x, y in zip(a, b)]
    cuts = [0, 3, 6, 9, 12, 15, 18, 22, 26, 30, 35, 41, 47, 56, 70, 92]
    for bearing in (349, 109, 229):
        for z0, z1 in zip(cuts, cuts[1:]):
            r0, r1, half = at_height((z0 + z1) / 2)
            p.append(part(palm_section(bearing, r0, r1, half), base + z0, base + z1))
    # The turret between the palms' tops, 10 m across, under its dome.
    p.append(part(s.circle(0, 0, 5.0, 24), base + 47, base + 76, 6.0, 'dome'))
    # Its mark: the three palms as seen from the south stair, the turret between them.
    mark = ['.##.....##.',
            '.##.###.##.',
            '.##.#.#.##.',
            '..#.###.#..',
            '..##.#.##..',
            '...##.##...',
            '...##.##...',
            '..##...##..',
            '.##.....##.',
            '##.......##',
            '###########']
    # Seen from the grand stair on the south, where the museum's entrances are: the camera looks north-north-east.
    return {'o': [ring], 'p': p, 'v': 15, 'g': mark}
