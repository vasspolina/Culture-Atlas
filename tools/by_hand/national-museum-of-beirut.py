"""National Museum of Beirut, Damascus Road at the Museum crossroads (Antoine Nahas and Pierre Leprince-Ringuet, 1930
to 1937, opened 1942; Nuhad Es-Said Pavilion, Raed Abillama Architects, finished 2020, opened 2024).

The record's pin is the motorway junction named after the museum, about 225 m east-north-east of the building; the
building is OpenStreetMap way 26220147 (Wikidata Q2915627), whose outline fits the roof in aerial imagery and is kept
here. Sources: three photographs of the front on Wikimedia Commons ("Nationalmuseum Beirut Front.jpg", "Beirut National
Museum, Main Entrance, March 2017.jpg", "Beirut Museum.jpg"), Esri World Imagery over the site, and the pavilion's
drawings on ArchDaily (ground floor plan, north and east elevations, which carry the levels).
Published: the outline (67.4 m front; 26.2 m deep at the ends, 32.4 m at the wings, 36 m at the middle), the pavilion's
ground floor at +22.41 and roof at +29.15, so 6.7 m tall. Estimated from the photographs and the elevations, scaled by
the 20.9 m middle bay: the end bays 12.2 m, the wings 13.5 m with an attic to 15.0 m, the middle block 14.5 m with an
attic to 16.2 m, the papyrus columns 1.6 m thick and 10.3 m tall on a 1.2 m podium of steps. The glass roof over the
central hall, 48 by 10 m, is measured from the imagery; its height is a guess.
`along` runs north-west along the back (the side to the hippodrome) from the south corner of the building; `out` runs
north-east, toward Damascus Road and the crossroads. The front, with the portico, faces north-east at out = 36.
"""


def draw(h):
    s = h.site(321.7, 33.8779274, 35.5150145)
    part = h.part
    p = []
    mid = 33.7                     # the middle of the front
    # The main block behind the front: the full 26.2 m depth, wing height, with the long attic set back from the cornice.
    p.append(part(s.box(9.8, 57.5, 0, 26.2), 0, 13.5))
    p.append(part(s.box(11.3, 56.0, 1.5, 24.7), 13.5, 15.0))
    # The end bays, lower, set back from the wings on the front.
    p.append(part(s.box(0, 9.8, 0, 26.2), 0, 12.2))
    p.append(part(s.box(57.5, 67.4, 0, 26.2), 0, 12.2))
    # The wings either side of the portico, 6 m in front of the end bays.
    p.append(part(s.box(9.8, 23.25, 26.2, 32.4), 0, 13.5))
    p.append(part(s.box(44.15, 57.5, 26.2, 32.4), 0, 13.5))
    p.append(part(s.box(11.3, 23.25, 24.7, 30.9), 13.5, 15.0))
    p.append(part(s.box(44.15, 56.0, 24.7, 30.9), 13.5, 15.0))
    # The middle block: its back half solid, then the two piers that frame the portico, the entablature over the
    # columns, the cornice to 14.5 m and the raised attic to 16.2 m.
    a0, a1 = mid - 10.45, mid + 10.45
    p.append(part(s.box(a0, a1, 26.2, 32.4), 0, 14.5))
    p.append(part(s.box(a0, a0 + 2.7, 32.4, 36.0), 0, 14.5))
    p.append(part(s.box(a1 - 2.7, a1, 32.4, 36.0), 0, 14.5))
    p.append(part(s.box(a0 + 2.7, a1 - 2.7, 32.4, 36.0), 11.5, 14.5))
    p.append(part(s.box(a0 + 2.0, a1 - 2.0, 25.0, 34.5), 14.5, 16.2))
    # The four papyrus columns in the portico, on the podium.
    for d in (-5.3, -1.75, 1.75, 5.3):
        p.append(part(s.circle(mid + d, 34.8, 0.8, 16), 1.2, 11.5))
    # The broad flight of steps across the front of the portico and the wings.
    p.append(part(s.box(12.0, 55.4, 30.0, 40.0), 0, 1.2))
    # The glazed roof over the central hall, a long pitched skylight on the attic.
    p.append(part(s.box(16.0, 64.0, 14.5, 24.5), 15.0, 16.4, 1.4, 'gabled'))
    # The Nuhad Es-Said Pavilion at the west corner, by the Corniche: its above-ground hall, square to the Corniche,
    # and the low glazed link that runs from it to the museum's corner.
    box = [(103.6, -8.1), (92.1, 6.5), (81.9, -1.5), (93.4, -16.1)]
    p.append(part(s.ring(box), 0, 6.7))
    link = [(66.0, 0.0), (67.4, 0.0), (67.4, 3.0), (81.9, -1.5), (87.6, -8.8), (66.0, -6.0)]
    p.append(part(s.ring(link), 0, 5.5))
    # The ground the museum covers, as OpenStreetMap outlines it, and the pavilion's two pieces.
    outline = [[35.5150145, 33.8779274], [35.5152389, 33.8780745], [35.5151728, 33.8781439], [35.515224, 33.8781775],
               [35.5151302, 33.8782761], [35.5151611, 33.8782964], [35.515021, 33.8784438], [35.5149908, 33.878424],
               [35.514902, 33.8785174], [35.5148478, 33.8784819], [35.5147847, 33.8785482], [35.5145625, 33.8784026],
               [35.5150145, 33.8779274]]
    # Its mark: the front, the raised middle over four columns between the wings, on its steps.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Damascus Road, as in the photographs: the camera looks south-west at the portico.
    return {'o': [outline, s.ring(box), s.ring(link)], 'p': p, 'v': 232, 'g': mark}
