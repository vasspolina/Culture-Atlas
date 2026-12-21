"""Remai Modern, 102 Spadina Crescent East, Saskatoon (KPMB Architects, Bruce Kuwabara, with Architecture49; built
2013 to 2017, opened 21 October 2017).

Four long, cantilevered horizontal volumes in copper-coloured mesh and glass, stacked on a fully glazed ground floor,
on the west bank of the South Saskatchewan River; the Remai Arts Centre (Persephone Theatre) adjoins it to the
northeast and is not drawn here. Sources: KPMB's project page and its photographs (the south elevation from the River
Landing park, frontal; a view from the southwest along the riverbank; the glazed east end over the street), the
Wikipedia article (about 11,600 m2, four floors above ground, the atrium rising to the fourth level), OpenStreetMap
way 298718480 (name tag "Remai Modern"), and Esri World Imagery at zoom 19, whose roofs match that outline to a metre
or two. Published: four storeys and the floor area. Estimated from the frontal south elevation scaled by the plan
length (about 86 m): the glazed ground floor about 6 m, the second-level volumes to 14.5 m, the long top bar to
26.5 m, the eastern copper bar to 21 m, the glass box on it to 25 m. Plan positions are from the outline and the
aerial: the top bar that overhangs the west end by some 7 m beyond the walls below, the copper bar to its south that
hangs over the walk, the narrower west wing running north along the freeway side, and the glazed box that projects
east past the outline at the second floor.
`along` runs east, `out` runs south; both in metres from the record's pin, which lies on the building's west wing.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def box(e0, e1, n0, n1):
        # metres east and north of the pin
        return s.box(e0, e1, -n1, -n0)

    p = []
    # The glazed ground floor along the river front, and the west wing running north to the service court.
    p.append(part(box(-6, 51.2, -42.0, -17.0), 0, 6.0))
    p.append(part(box(-16.0, 9.0, -19.0, 29.0), 0, 13.0))
    p.append(part(box(-15.5, 9.0, 29.0, 35.0), 0, 5.0))
    # The central block over the atrium, between the west wing and the theatre, to the fourth level.
    p.append(part(box(-3.8, 16.2, -17.0, 16.0), 0, 21.0))
    # Second level: glass under the top bar, and the copper box that hangs south over the walk.
    p.append(part(box(-6, 22.0, -38.3, -19.0), 6.0, 14.5))
    p.append(part(box(-17.3, 6.3, -51.0, -38.3), 6.0, 14.5))
    # The long top bar (third and fourth levels), overhanging the west end; a skylight box on its roof.
    p.append(part(box(-24.0, 22.0, -38.3, -19.0), 14.5, 26.5))
    p.append(part(box(6.8, 14.1, -32.9, -19.6), 26.5, 28.0))
    # The eastern copper bar over glass, the glass box set on it, and the glazed box projecting east over the street.
    p.append(part(box(22.0, 51.2, -42.7, -20.5), 6.0, 21.0))
    p.append(part(box(24.2, 35.7, -37.5, -20.5), 21.0, 25.0))
    p.append(part(box(51.2, 61.0, -40.0, -21.0), 6.0, 13.0))

    # The ground it covers, as OpenStreetMap outlines it.
    o = [[-106.6680744, 52.123017], [-106.6679719, 52.1230176], [-106.6679468, 52.1235041], [-106.6675868, 52.1235008],
         [-106.6676008, 52.123339], [-106.6674828, 52.1233324], [-106.6674958, 52.123043], [-106.6670304, 52.1230378],
         [-106.6670319, 52.1230051], [-106.6669755, 52.1230042], [-106.6669777, 52.1228325], [-106.6669782, 52.1228047],
         [-106.6676338, 52.1228131], [-106.6676348, 52.1227294], [-106.6679777, 52.1227315], [-106.6679797, 52.1228429],
         [-106.6680765, 52.1228452], [-106.6680744, 52.123017]]
    # Its mark: the south elevation, the top bar cantilevered west over the stacked boxes and the glazed ground floor.
    mark = ['######.....',
            '######.###.',
            '######.###.',
            '..#########',
            '..####.####',
            '..#.#.#.#.#',
            '..#########']
    # Seen from the river park, looking north at the south elevation.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
