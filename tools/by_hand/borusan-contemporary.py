"""Borusan Contemporary in Perili Köşk (Yusuf Ziya Paşa Yalısı), Baltalimanı Hisar Caddesi, Rumelihisarı, Istanbul.

Begun about 1910 for Yusuf Ziya Paşa in red brick (the bricks said to come from Britain); left unfinished for decades
after the First World War, completed and restored to its original design by Hakan Kıran in 1995 to 2000. Borusan
Holding leases it as offices and opens it on weekends as Borusan Contemporary. The original architect is not named.

The house stands on the steep slope above the Bosphorus shore road, just south of the European pier of the Fatih
Sultan Mehmet Bridge, and is known from the water (east). Seen from there: a grey stone-clad base of about four storeys
with balconies, which runs further north than the brick; above it a red-brick block of four storeys under a projecting
roof slab with a terrace; at its south-east corner a round tower that rises through the brick and ends, above the roof,
in a slim one-storey turret with a ring cornice and a slate cone. The north part of the brick block is a storey lower.

Sources: OpenStreetMap way 884165212 "Perili Köşk" (a square of about 17.5 m, building:levels 9, no height), used for
the outline and frame; Turkish Wikipedia "Perili Köşk (İstanbul)" (nine storeys, dates, owner); Wikimedia Commons
"Yusuf Ziya Pasha Mansion.jpg" and "Yusuf Ziya Pasha Mansion from Bosphorus.jpg" (both from the water, south-east).
Published: nine storeys. Estimated, from storeys of about 3.6 to 3.8 m counted in the photographs: stone base 15.5 m,
brick block 29 m (its north part 25 m), turret to 34 m, spire tip 38 m; the split of the footprint between the brick
block and the stone-only north part, and the tower's size (about 4 m across). Everything is drawn from the shore-road
level; the slope behind (west) rises, so from the hill side the house shows fewer storeys.

Frame: h.site(354.5) at the south-east corner of the mapped square: `along` runs north up the Bosphorus front,
`out` runs east toward the water (the house lies at negative out), in metres.
"""

LAT, LON = 41.0890020, 29.0566781   # south-east corner of OSM way 884165212


def draw(h):
    s = h.site(354.5, LAT, LON)
    part = h.part
    D = -17.5                      # west wall (out)
    o = [s.box(0, 17.6, D, 0)]
    p = [
        # stone-clad base under the whole square
        part(s.box(0, 17.6, D, 0), 0, 15.5),
        # north part: stone storeys with a roof terrace, beside the brick
        part(s.box(13, 17.6, D, 0), 15.5, 17),
        # red-brick block: south part full height, north part a storey lower
        part(s.box(0, 9, D + 1, -0.8), 15.5, 28.6),
        part(s.box(9, 13, D + 1, -0.8), 15.5, 24.8),
        # projecting roof slabs
        part(s.box(-0.6, 9.6, D + 0.4, -0.2), 28.6, 29.2),
        part(s.box(8.8, 13.6, D + 0.4, -0.2), 24.8, 25.4),
        # round tower at the south-east corner, through the brick
        part(s.circle(1.6, -1.6, 2.1), 6, 29.2),
        # turret above the roof, ring cornice, slate cone
        part(s.circle(1.6, -1.6, 1.6), 29.2, 33.4),
        part(s.circle(1.6, -1.6, 2.1), 33.4, 33.9),
        part(s.circle(1.6, -1.6, 1.8), 33.9, 38.2, 4.3, 'cone'),
    ]
    # Its mark: the brick block with its corner turret and pointed cone, from the water.
    mark = ['...#.......',
            '...#.......',
            '..###......',
            '..###......',
            '#########..',
            '#.#.#.#.#..',
            '#########..',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '###########']
    # From the Bosphorus, south-east of the house, looking north-west at the front and the tower.
    return {'o': o, 'p': p, 'v': 295, 'g': mark}
