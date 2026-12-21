"""Arab-Hebrew Theatre of Jaffa (Al-Saraya), in the Old Saraya House, 10 Mifratz Shlomo Promenade, Old Jaffa.

The record is an organisation: two theatre companies, Teatron Mekomi (1990) and Al-Saraya (1998), that share one
building given to them by the Tel Aviv municipality. That building is the Old Saraya (Al-Saraya al-'Atika), the
Ottoman government house of Jaffa (18th to early 19th century), a two-storey block of sandstone ashlar. The Jaffa
Museum of Antiquities uses its southern part, and the theatre its northern part. No other record draws it. The model
draws the whole house. The Hammam on its south-west side, a separate building, is not drawn.

Sources: OpenStreetMap way 103822465 "The Old Saray" (outline only, no heights), with the theatre node 1198970770
inside its north-west part. On the Esri World Imagery aerial the outline fits the roofs to within a metre or two. The
aerial shows a lower stone wing to the north-west, a large grey-roofed block in the middle and east, and a smaller
grey-roofed annex to the south-east. A plaza with a red-and-white paving grid lies along the east side. Photographs
seen: Wikimedia Commons "Arab-Hebrew theater P1060500" (the east front on that plaza: two storeys of ashlar, two
arched upper windows, arched ground-floor doors, a flat roof with a railing and a taller buttressed corner at the north
end, where the entrance is) and "Arab-Hebrew theater 28 Oct 2011" (the entrance). No heights are published. All of them
are estimated from the stone courses and the doors in the photograph: about 10 m to the parapet on the east front, 11 m
at the corner, with the north-west wing and the south-east annex lower.

Frame: h.site(0) at 32.0548, 34.7541: `along` runs north, `out` runs east, in metres.
"""

LAT, LON = 32.0548, 34.7541

# The mapped outline (way 103822465) in (north, east) metres from the frame's origin.
OUTLINE = [(8.0, 16.8), (15.7, -5.8), (22.3, -3.6), (23.5, -17.3), (0.0, -26.1), (-4.9, -13.3),
           (-11.5, -16.4), (-18.9, 2.3), (-23.8, 14.7), (-12.8, 20.1), (-8.9, 10.2)]


def draw(h):
    s = h.site(0, LAT, LON)
    part = h.part
    whole = s.ring(OUTLINE)
    p = [
        # The whole house at the height of its lower north-west wing.
        part(whole, 0, 8.0),
        # The main block behind the east front, under the large grey roof.
        part(s.ring([(15.7, -5.8), (8.0, 16.8), (-8.9, 10.2), (-1.8, -12.6)]), 0, 10.0),
        # The south-east annex, the museum's end.
        part(s.ring([(-8.9, 10.2), (-12.8, 20.1), (-23.8, 14.7), (-18.9, 2.3), (-10.5, -1.0)]), 0, 9.0),
        # The buttressed north corner of the east front, by the theatre's entrance.
        part(s.ring([(8.0, 16.8), (9.2, 13.3), (5.9, 12.0), (4.7, 15.5)]), 0, 11.0),
    ]
    # Its mark: the east front, flat-topped with a taller corner, two arched windows over arched doors.
    mark = ['.........##',
            '###########',
            '#.........#',
            '#.##...##.#',
            '#.##...##.#',
            '#.........#',
            '#.##.##.###',
            '#.##.##.#.#',
            '###########']
    # Seen from the plaza to the east-south-east, looking west-north-west at the theatre's front.
    return {'o': [whole], 'p': p, 'v': 290, 'g': mark}
