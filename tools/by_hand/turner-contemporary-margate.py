"""Turner Contemporary, The Rendezvous, Margate (David Chipperfield Architects, 2006 to 2011; opened 16 April 2011).

Six identical two-storey volumes clad in etched glass, each under a mono-pitched zinc roof that rises to the north, so
that a clerestory high on each north wall lights the upper galleries (Chipperfield's project page, Arup, the Concrete
Centre). Sources: OpenStreetMap way 113280774 ("Turner Contemporary Gallery", roof:shape skillion), whose stepped outline
gives the plan; Wikimedia Commons photographs "Turner Contemporary from the sea.jpg" (the sea front, four volumes side
by side), "North side of Turner Contemporary gallery Margate Kent England.jpg" (from the harbour arm),
"Turner Contemporary roofscape.jpg" (the mono-pitch ends) and "Turner contemporary April 2010 from north.jpg".

Published: six identical volumes, mono-pitch roofs rising north, two storeys (the gallery itself says three), about
20 m high (Wikipedia; Dezeen 2007). Estimated: the split of the outline into six volumes (four bays about 19.5 m wide
along the front; the two middle bays are two volumes deep, about 13.4 m each, the end bays one), the high side at
18 m and the low side at 14.5 m (the roofs look shallow in the photographs from the sea and the harbour).

`along` runs north-east along the sea front (bearing 59); `out` runs inland, south-east, away from the sea. The sea
faces are at out = 11 to 23; the pin is on the forecourt about 11 m seaward of the nearest wall.
"""


def draw(h):
    s = h.site(59, 51.391514, 1.38199)
    TOP, ROOF, FALLS = 18.0, 3.5, 149     # high side to the north-west, the roof falling inland

    def vol(a0, a1, o0, o1):
        return [[s.box(a0, a1, o0, o1)], 0, TOP, ROOF, 'skillion', FALLS, 0]

    p = [
        vol(11.0, 30.0, 18.1, 29.5),       # north-east end bay
        vol(-8.8, 11.0, 11.2, 24.7),       # front of the second bay, nearest the sea
        vol(-8.8, 11.0, 24.7, 38.2),       # behind it
        vol(-27.6, -8.8, 15.9, 29.25),     # front of the third bay
        vol(-27.6, -8.8, 29.25, 42.6),     # behind it
        vol(-47.6, -27.6, 22.8, 35.0),     # south-west end bay
    ]
    # The ground the building covers, as OpenStreetMap outlines it (way 113280774).
    o = [[1.3824954, 51.3915137], [1.3822578, 51.3914254], [1.3822078, 51.3914778], [1.3819648, 51.3913875],
         [1.3820004, 51.3913502], [1.3817635, 51.3912621], [1.3818142, 51.391209], [1.3815717, 51.3911189],
         [1.3816616, 51.3910247], [1.3819129, 51.3911181], [1.3819233, 51.3911071], [1.3819683, 51.39106],
         [1.3821976, 51.3911452], [1.3821647, 51.3911797], [1.3824086, 51.3912702], [1.3823436, 51.3913384],
         [1.3825792, 51.3914258], [1.3824954, 51.3915137]]
    # Its mark: the sea front as in the photograph from the sands, four flat-topped glass blocks of stepped height
    # standing on the sea wall.
    mark = ['...........',
            '..###......',
            '..######...',
            '###########',
            '###########',
            '###########',
            '###########',
            '...........',
            '###########']
    # Seen from the sea: the camera looks south-east at the north-west front.
    return {'o': [o], 'p': p, 'v': 149, 'g': mark}
