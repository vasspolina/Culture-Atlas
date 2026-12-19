"""Artspeak, 233 Carrall Street, Gastown, Vancouver: the south shopfront of the Bodega Hotel and Saloon building,
225-233 Carrall Street (John Wesley Mallory for John Badock Lovell, 1900, replacing the wooden Bodega Hotel of 1886;
turned into live-work studios, Bodega Studios, by Marshall Fisher Architects in 1993). Artspeak bought its unit in 1996.

A three-storey masonry commercial block on the west side of Carrall Street, between the stone Boulder Hotel (1890) on
the corner of West Cordova Street to the south and Trounce Alley to the north. The street front is painted dark grey:
tall shopfronts under a dentilled band, a second floor of square windows, a third floor of round-arched windows under
scalloped hoods, set in groups between broad pilasters that rise a little above the flat parapet. The north wall, on
Trounce Alley, is bare brick with a chimney near the front. The roof is flat.

Sources: OpenStreetMap (way 136251330, "Bodega Studios", 229 Carrall Street, alt name Bodega Hotel and Saloon; the
Artspeak Gallery node, 233 Carrall Street, stands inside it); Heritage Site Finder and the Canadian Register of
Historic Places (three storeys, masonry, 1900, Mallory, Lovell); photographs: Wikimedia Commons "Bodega Hotel 01.JPG"
(from the north-east, showing the alley wall and chimney), "Bodega Hotel 02.JPG" (the front, square on) and the
Heritage Site Finder photograph by Andrea Lenke (the front with the Boulder Hotel's stone on its left).

Published: three storeys, the date and the architect. Plan: the mapped outline, which is believable: 24 m of front on
Carrall Street, the party wall with the Boulder Hotel and the Trounce Alley wall running with the West Cordova grid
(bearing about 286), and the back wall following the lot lines of 15 West Cordova Street behind, so the building is
17 m deep at the south end and 8 m at the alley. Estimated from the photographs (people on the pavement for scale):
12.6 m to the roof, the parapet to 13.3 m, the pilaster heads to 13.7 m at the ends and at the three group divisions
(at about a third, 58 % and 80 % of the front from the south), the chimney to 14.8 m.

`along` runs north up Carrall Street along the front, from the building's south-east corner (the corner with the
Boulder Hotel, along = 0) to the alley corner (along = 23.8); `out` runs east, out of the front, so the building lies
at negative out. The pin stands on the building, about 5 m behind the front.
"""
import math

OUTLINE = [[-123.10454, 49.2829877], [-123.1044297, 49.2829643], [-123.104444, 49.2827509], [-123.1046753, 49.2827934],
           [-123.1046535, 49.2828472], [-123.104604, 49.2828403], [-123.10454, 49.2829877]]
SE = [-123.104444, 49.2827509]      # front, at the party wall with the Boulder Hotel
NE = [-123.1044297, 49.2829643]     # front, at Trounce Alley
SW_WALL = [-123.1046753, 49.2827934]   # the party wall's far end
NW_WALL = [-123.10454, 49.2829877]     # the alley wall's far end

ROOF = 12.6
PARAPET = 13.3
PIER = 13.7


def draw(h):
    k = math.cos(math.radians(SE[1])) * 111320
    bearing = math.degrees(math.atan2((NE[0] - SE[0]) * k, (NE[1] - SE[1]) * 111320))
    s = h.site(bearing, SE[1], SE[0])
    part = h.part
    length = s.of(NE)[0]
    # Directions of the two side walls in the frame, per metre of depth (out) behind the front.
    sa, so = s.of(SW_WALL)
    na, no = s.of(NW_WALL)
    no -= s.of(NE)[1]
    na -= length

    def on_south(d):
        return (sa / -so * d, -d)

    def on_north(d):
        return (length + na / -no * d, -d)

    def strip(a0, a1, d0, d1):
        """A piece of the front between along a0 and a1 (clipped to the side walls) and depths d0 to d1."""
        pts = []
        for a, d in ((a0, d0), (a1, d0), (a1, d1), (a0, d1)):
            lo, hi = on_south(d)[0], on_north(d)[0]
            pts.append((min(max(a, lo), hi), -d))
        return s.ring(pts)

    p = [part(OUTLINE, 0, ROOF)]
    # The parapet along the street front and returned a little along the alley wall.
    p.append(part(strip(-1, length + 1, 0, 0.6), ROOF, PARAPET))
    p.append(part(s.ring([on_north(0.6), on_north(4.0), (on_north(4.0)[0] - 0.5, -4.0), (on_north(0.6)[0] - 0.5, -0.6)]),
                  ROOF, PARAPET))
    # The pilaster heads: the two ends and the three divisions between the window groups.
    for f in (0.0, 0.33, 0.58, 0.80, 1.0):
        a = f * length
        p.append(part(strip(a - 0.45, a + 0.45, 0, 0.7), PARAPET, PIER))
    # The chimney on the alley wall, near the front.
    c = on_north(2.6)[0]
    p.append(part(s.ring([(c - 0.9, -2.1), (c, -2.1), (c, -3.1), (c - 0.9, -3.1)]), ROOF, 14.8))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': round((bearing + 270) % 360),
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
        ],
    }
