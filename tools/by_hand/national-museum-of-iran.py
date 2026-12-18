"""National Museum of Iran, Tehran: the Museum of Ancient Iran (Iran Bastan; Andre Godard and Maxime Siroux, built
1935 to 1937) and, east of it on the same grounds, the Museum of the Islamic Era (white travertine, finished in the
1990s).

OpenStreetMap outlines both buildings (relation 5581508, the Ancient Iran building with its two courts; way 211028558,
the stepped cross of the Islamic museum) but gives no heights. The outlines are kept here and the heights come from
photographs (Wikimedia Commons: the south front with the great arch, seen from the forecourt; the view out through the
arch; the long brick side; the Islamic museum's south entrance block and a corner view of it). Published: the two
storeys, the brick, the entrance arch modelled on the Taq Kasra at Ctesiphon, about 11,000 square metres. Estimated
from the photographs, scaled by the mapped widths: the Ancient Iran block 15 m to the cornice, its two end pavilions
16.5 m, the arch about 9 m wide and 12.5 m high, the porch behind it about 6 m deep; the Islamic museum 17.5 m, its
south entrance block 19 m. The courts are left open; the north end (library) is given the main height, unseen.

`along` runs east, with the south front (the Ancient Iran front lies between along = -65 and -23.5); `out` runs south,
toward Emam Khomeini Street; the front's face is at out = 33.4 (pavilions 36.6).
"""

ANCIENT = [[51.4147711, 35.6875674], [51.4146779, 35.6875681], [51.4146765, 35.687445], [51.4145505, 35.6874459],
           [51.4145519, 35.6875708], [51.4144535, 35.6875715], [51.4144512, 35.6873752], [51.4144231, 35.6873754],
           [51.4144165, 35.6868194], [51.4143797, 35.6868197], [51.4143779, 35.686666], [51.4144787, 35.6866652],
           [51.4144791, 35.6866948], [51.4145944, 35.6866939], [51.414731, 35.6866928], [51.4147307, 35.6866646],
           [51.4148364, 35.6866637], [51.4148381, 35.6868118], [51.4147999, 35.6868121], [51.4148065, 35.6873733],
           [51.4147688, 35.6873736], [51.4147711, 35.6875674]]
ISLAMIC = [[51.4153258, 35.6867763], [51.4155586, 35.6867763], [51.4155586, 35.686883], [51.4156566, 35.686883],
           [51.4156566, 35.6869694], [51.415793, 35.6869694], [51.415793, 35.6871516], [51.4156566, 35.6871516],
           [51.4156566, 35.6872353], [51.4155586, 35.6872353], [51.4155586, 35.6873501], [51.4153258, 35.6873501],
           [51.4153258, 35.6872353], [51.4152244, 35.6872353], [51.4152244, 35.6871516], [51.4150881, 35.6871516],
           [51.4150881, 35.6869694], [51.4152244, 35.6869694], [51.4152244, 35.686883], [51.4153258, 35.686883],
           [51.4153258, 35.6867763]]


def draw(h):
    s = h.site(90.5)        # the Ancient Iran building, turned half a degree off the meridian
    t = h.site(90.0)        # the Islamic museum, square to it
    part = h.part
    p = []
    H = 15.0

    def box(a0, a1, o0, o1, top, base=0.0, site=s):
        p.append(part(site.box(a0, a1, o0, o1), base, top))

    # Museum of Ancient Iran. The main block, built around its two courts.
    box(-61.6, -52.2, -42.4, 19.5, H)
    box(-36.8, -27.0, -42.4, 19.5, H)
    box(-52.2, -36.8, -42.4, -33.2, H)
    box(-52.2, -36.8, -16.9, -6.9, H)
    box(-52.2, -36.8, 8.6, 19.5, H)
    # The north end, two wings either side of a recess.
    box(-59.0, -50.1, -64.2, -42.4, H)
    box(-38.7, -30.3, -64.0, -42.4, H)
    box(-50.1, -38.7, -50.3, -42.4, H)
    # The south front: the two end pavilions, a little taller and standing forward.
    box(-65.0, -55.9, 19.5, 36.6, 16.5)
    box(-33.1, -23.5, 19.5, 36.6, 16.5)
    # Its middle, with the great arch: a porch 9 m wide and 6 m deep, open to the forecourt.
    box(-55.9, -49.2, 19.5, 33.4, H)
    box(-40.2, -33.1, 19.5, 33.4, H)
    box(-49.2, -40.2, 19.5, 27.4, H)
    # The arch itself, stepped: springing low at the sides, 12.5 m at its crown.
    box(-49.2, -48.2, 27.4, 33.4, H, 7.5)
    box(-41.2, -40.2, 27.4, 33.4, H, 7.5)
    box(-48.2, -46.9, 27.4, 33.4, H, 10.5)
    box(-42.5, -41.2, 27.4, 33.4, H, 10.5)
    box(-46.9, -42.5, 27.4, 33.4, H, 12.5)

    # Museum of the Islamic Era: the stepped cross, and its south entrance block standing above it.
    p.append(part(ISLAMIC, 0, 17.5))
    box(20.4, 41.5, 11.9, 23.8, 19.0, 0.0, t)

    mark = ['##.......##',
            '###########',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    # From the forecourt, looking north at the brick front and its arch.
    return {'o': [ANCIENT, ISLAMIC], 'p': p, 'v': 0, 'g': mark}
