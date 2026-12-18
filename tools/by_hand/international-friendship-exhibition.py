"""International Friendship Exhibition, Mount Myohyang, Hyangsan (opened 26 August 1978): the hall for the gifts to
Kim Il Sung.

What stands above ground is a chain of concrete halls in the Korean timber manner, 137 m long and about 48 m wide, on
the west bank of the stream with the hill straight behind: an entrance pavilion at the north end, a cross hall behind
it, a small court between two ranges, the main hall, and a south hall; each carries green-tiled hipped-and-gabled
roofs over a skirt of eaves, and none has a window. Most of the rooms are tunnelled into the hill to the west.

Sources. The outline and its place are OpenStreetMap's (way 443374598, named, start_date 1978): the pin sits inside
it, on the main hall. The roofs and their order come from aerial imagery (Esri World Imagery) laid over that outline;
the imagery lies about 6 m east of the outline, and the parts were put back by that much. The entrance front comes
from two photographs taken on the forecourt (Wikimedia Commons, "International Friendship Exhibition 2014.jpg" and
"International Friendship Exhibition in North Pyongan.jpg", both geotagged at the north end) and one of the porch.
No view of the river side or of the whole building was found.

Published: the opening date, and that the building is windowless (Wikipedia). No height or plan dimension is
published. Every height here is an estimate: the entrance front measured against the guards at the door (porch roof
about 6 m, lower eaves about 11.5 m, ridge about 22 m), the halls behind set from their roof spans and shadows.
The plan dimensions are the mapped outline's and the imagery's.

Not drawn: the blue-roofed shed that adjoins the south end (OpenStreetMap way 1086985337, a separate building), and the
second hall, for the gifts to Kim Jong Il, which stands 350 m to the west-north-west (way 401765235).

`along` runs up the building's long axis towards the entrance (bearing 343.5); `out` runs to its right, towards the
stream (east-north-east); the hill is at negative `out`. The entrance front is at along = 78.
"""

# The ground the building covers, as OpenStreetMap outlines it.
OUTLINE = [[126.2301287, 40.0072835], [126.2301803, 40.0071499], [126.2300338, 40.0071168], [126.2301019, 40.0069404],
           [126.2301336, 40.0069476], [126.2302933, 40.0065337], [126.2301892, 40.0065101], [126.2302231, 40.0064222],
           [126.230135, 40.0064022], [126.2302194, 40.0061836], [126.2303013, 40.0062021], [126.2303159, 40.0061642],
           [126.2306969, 40.0062505], [126.2307039, 40.0062324], [126.23078, 40.0062496], [126.2306927, 40.0064758],
           [126.2308553, 40.0065126], [126.2305243, 40.0073699], [126.2304865, 40.0073613], [126.2304676, 40.0074101],
           [126.2303981, 40.0073943], [126.2303788, 40.0074444], [126.23026, 40.0074174], [126.2301469, 40.0073918],
           [126.2301839, 40.007296], [126.2301287, 40.0072835]]


def draw(h):
    s = h.site(343.5)
    part = h.part
    p = []

    def hall(a0, a1, o0, o1, base, eave, top, over=2.5):
        """A storey of wall with a tiled roof whose eaves stand out past it."""
        p.append(part(s.box(a0, a1, o0, o1), base, eave))
        p.append(part(s.box(a0 - over, a1 + over, o0 - over, o1 + over), eave, top, top - eave, 'hipped'))

    # The lower storeys, in grey stone and blind lattice, over the whole outline.
    p.append(part([[round(x, 6), round(y, 6)] for x, y in OUTLINE], 0, 6.0))

    # The entrance pavilion at the north end: a porch roof on two piers, a balcony storey under a skirt of eaves, and
    # an upper storey under the top roof.
    p.append(part(s.box(78.2, 84.5, -9.0, 14.5), 5.0, 6.2))
    p.append(part(s.box(81.5, 84.0, -6.5, -3.5), 0, 5.0))
    p.append(part(s.box(81.5, 84.0, 9.0, 12.0), 0, 5.0))
    hall(61.5, 76.5, -8.5, 13.5, 6.0, 11.5, 14.0)
    hall(64.5, 73.5, -5.5, 10.5, 14.0, 17.5, 22.0)

    # The cross hall behind it, wider than the pavilion, with a small roof across its west end.
    hall(41.0, 55.0, -22.5, 20.0, 6.0, 12.5, 18.5)
    hall(43.5, 54.5, -23.0, -13.5, 12.5, 14.5, 20.0, 1.5)

    # The range along the stream, from the cross hall to the main hall: one long low roof.
    hall(-18.0, 39.0, 13.0, 20.2, 6.0, 9.5, 12.5, 2.0)
    # The range on the hill side of the court, with a raised roof at its south end.
    hall(13.0, 36.0, -20.0, -6.5, 6.0, 10.5, 14.0, 2.0)
    hall(13.5, 24.0, -11.5, -2.5, 10.5, 14.0, 17.5, 1.5)

    # The main hall, where the pin is: the tallest, two tiers of eaves under the big roof, a small roof at its west end.
    hall(-18.5, 7.0, -16.5, 13.5, 6.0, 12.0, 15.0)
    hall(-14.5, 4.5, -12.5, 10.0, 15.0, 17.5, 20.0, 2.0)
    hall(-10.5, 2.5, -9.0, 7.5, 20.0, 22.5, 27.0, 2.0)
    hall(-13.0, 5.0, -24.5, -17.5, 6.0, 12.0, 16.0, 1.5)

    # The south hall: a broad roof across the building and a second one running south from its middle.
    hall(-42.0, -24.0, -32.0, 2.0, 6.0, 12.0, 18.5)
    hall(-54.5, -40.0, -22.0, -4.0, 6.0, 12.0, 17.0, 2.0)

    # Its mark on the map: the entrance front, two roofs with spread eaves over the porch.
    mark = ['...#####...',
            '.#########.',
            '...#####...',
            '..#######..',
            '###########',
            '...#####...',
            '...#####...',
            '###########',
            '.##.....##.',
            '.##.###.##.',
            '.##.###.##.']
    # Seen from the forecourt at the north end, as visitors arrive: the camera looks south-south-east down the axis.
    return {'o': [[[round(x, 6), round(y, 6)] for x, y in OUTLINE]], 'p': p, 'v': 164, 'g': mark}
