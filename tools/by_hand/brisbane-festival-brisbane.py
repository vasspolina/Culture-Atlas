"""Brisbane Festival: its head office, Festival House, 381 Brunswick Street, Fortitude Valley (John Hall and Son, 1890,
built as the Dixson and Sons tobacco factory; refitted by Arts Queensland in 1998 as offices for arts companies).

The festival is held across the city in venues it hires; the building that is its own is the head office on Level 2 of
Festival House, the state-owned arts building on the western corner of Brunswick and Ivory Streets, where the record's
pin stands (2 m off the northwest wall). Sources: the festival's contact details (Level 2, 381 Brunswick Street); Arts
Queensland's page (four-level retail and office building, built 1890 as a tobacco factory); a photograph of the corner
from across the Brunswick/Ivory junction (Flickr, "The Dixson & Sons Building"); Esri aerial imagery. Published: four
storeys, the corner, the 1890 date. Estimated: the heights (ground floor about 5 m, the parapet about 17 m, measured
on the photograph against the ground floor), the raised corner, the rear wing a little lower than the front block, the
roof plant and the awning. The footprint is OpenStreetMap's (way 749147444), which the aerial view confirms.
`along` runs down Brunswick Street from the north corner towards Ivory Street (the frontage is 20.6 m); `out` runs
from the Brunswick Street wall back into the block, to the rear wall at 24.9 m.
"""

LAT, LON = -27.4593956, 153.0360291   # the north corner, on Brunswick Street


def draw(h):
    s = h.site(131, LAT, LON)
    part = h.part
    outline = s.ring([(0.0, 0.0), (20.6, 0.0), (20.6, 21.2), (14.3, 21.2), (14.3, 25.4), (18.1, 25.4), (18.1, 28.0),
                      (11.1, 28.0), (11.1, 24.9), (0.0, 24.9)])
    p = []
    # The front block, four storeys, its roof deck behind the parapet.
    p.append(part(s.box(0, 20.6, 0, 21.2), 0, 16.0))
    # The parapet on the two street fronts, and the raised piers at the corner and at the north end.
    p.append(part(s.box(0, 20.6, 0, 0.5), 16.0, 17.0))
    p.append(part(s.box(20.1, 20.6, 0, 21.2), 16.0, 17.0))
    p.append(part(s.box(18.2, 20.6, 0, 2.4), 16.0, 18.0))
    p.append(part(s.box(0, 1.8, 0, 1.8), 16.0, 17.6))
    p.append(part(s.box(0, 0.5, 0.5, 24.9), 16.0, 16.6))
    # The rear wing along the back wall, and the stair block that stands out of it.
    p.append(part(s.box(0, 14.3, 21.2, 24.9), 0, 15.4))
    p.append(part(s.box(11.1, 18.1, 24.9, 28.0), 0, 16.6))
    # Plant and the lift room on the roof.
    p.append(part(s.box(6.0, 10.5, 8.0, 12.0), 16.0, 17.9))
    p.append(part(s.box(12.0, 14.5, 15.0, 19.0), 16.0, 18.4))
    # The street awning along Brunswick Street.
    p.append(part(s.box(0.5, 20.6, -2.6, 0), 3.3, 3.6))
    return {
        'o': [outline],
        'p': p,
        'v': 250,
        'g': [
            '##.......##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '###########',
        ],
    }
