"""Ateneum, Helsinki (Theodor Hoijer, 1887; renovated by LPR Architects 1979 to 1991, west court glazed 2000).

OpenStreetMap outlines the block well (way 8033120, "Ateneum", 3 levels) but has no tools/by_hand/mapped file and no
heights, so the outline is kept as mapped and the volumes are set on it from photographs: the north facade on
Kaivokatu head on (Wikimedia Commons, "Ateneum main facade", "Art museum Ateneum in Kluuvi ... 2014"), two views down
from the railway station tower, 1920s and 1930s (Helsinki City Museum, on Commons), a view down Kaisaniemenkatu, and
Esri World Imagery from above, which shows a closed block of four wings round two courts split by a middle range: the
west court under the flat glass roof of 2000, the east court open with a low roof in it, a glass lantern over the
south end of the middle range.

Published: the plan comes from the mapped outline, about 77 m along Kaivokatu by 50 m deep; the central bay stands
2 m proud of the facade, 20 m wide. Estimated from the photographs (facade 77 m wide as the scale): cornice 19 m,
roof ridges 23 m, the central pediment 15 m wide rising to 25 m with its acroterion to 26.5 m, the corner pavilions
8 m wide with north gables to 22.5 m, wing depths read off the aerial view (north 11 m, east and west 14 m, south
14 m), the glazed court roof at 15 m and the roof in the east court at 5 m.

`along` runs east along the Kaivokatu facade (bearing 87.5); `out` runs south, into the block. The facade line
is out = -25.3, the back (Ateneuminkuja side) out = 24.5; the west and east ends are along = -38.5 and 38.4.
"""

OUTLINE = [[[24.9447717,60.1698154],[24.9444956,60.1698084],[24.9444744,60.1698084],[24.9444736,60.169802],[24.9444699,60.1697974],[24.944464,60.1697933],[24.9444515,60.1697904],[24.9444407,60.1697895],[24.9444291,60.1697902],[24.9444176,60.169794],[24.9444099,60.1697989],[24.9444077,60.1698096],[24.9443866,60.1698091],[24.9442857,60.1698068],[24.9442881,60.1698043],[24.9439043,60.1697951],[24.9438172,60.1697937],[24.9437851,60.1697936],[24.9437838,60.1697863],[24.9437774,60.1697816],[24.943767,60.1697764],[24.9437553,60.1697744],[24.9437415,60.1697761],[24.9437291,60.1697792],[24.9437204,60.1697846],[24.943718,60.1697918],[24.9436953,60.1697923],[24.9436953,60.1697854],[24.943418,60.1697794],[24.9434198,60.1697827],[24.9434107,60.1697825],[24.9434073,60.1698027],[24.9434038,60.1698228],[24.9433519,60.1702316],[24.9433862,60.1702322],[24.9434032,60.1702326],[24.9434032,60.1702243],[24.9434407,60.1702246],[24.9434414,60.1702333],[24.9434997,60.1702353],[24.9435004,60.1702286],[24.9438646,60.1702385],[24.9438639,60.1702556],[24.9439289,60.1702557],[24.9439293,60.1702649],[24.9439752,60.1702654],[24.9439762,60.170256],[24.9439831,60.1702563],[24.9440485,60.1702588],[24.9441111,60.1702603],[24.9441197,60.1702607],[24.94412,60.1702694],[24.944163,60.1702705],[24.9441635,60.1702623],[24.944182,60.1702625],[24.9442303,60.1702633],[24.9442314,60.1702489],[24.9445891,60.1702567],[24.9445884,60.1702644],[24.9446412,60.1702642],[24.9446421,60.1702583],[24.9446796,60.1702595],[24.944679,60.1702648],[24.9447086,60.1702648],[24.9447401,60.1702653],[24.9447441,60.1702197],[24.9447539,60.1702199],[24.9447589,60.1701626],[24.9447625,60.1701626],[24.9447637,60.1701487],[24.9447508,60.1701484],[24.9447538,60.1701141],[24.9447574,60.1701142],[24.9447585,60.1701021],[24.9447491,60.1701019],[24.9447638,60.1699327],[24.9447764,60.169933],[24.9447782,60.1699128],[24.9447742,60.1699128],[24.9447772,60.1698775],[24.9447819,60.1698776],[24.9447837,60.1698571],[24.9447794,60.169857],[24.9447813,60.1698368],[24.9447829,60.1698156],[24.9447717,60.1698154]]]


def draw(h):
    s = h.site(87.5, 60.17002, 24.94407)
    part = h.part
    p = []
    eave, ridge = 19.0, 23.0
    # The four wings, hipped.
    p.append(part(s.box(-38.6, 38.4, -25.3, -14.5), 0, ridge, ridge - eave, 'hipped'))     # north, on Kaivokatu
    p.append(part(s.box(-38.6, -24.2, -25.3, 24.5), 0, ridge, ridge - eave, 'hipped'))     # west, on Keskuskatu side
    p.append(part(s.box(24.2, 38.4, -25.6, 24.5), 0, ridge, ridge - eave, 'hipped'))       # east, on the park
    p.append(part(s.box(-38.6, -20.0, 10.5, 24.6), 0, ridge, ridge - eave, 'hipped'))      # south-west corner
    p.append(part(s.box(22.0, 38.4, 10.5, 24.6), 0, ridge, ridge - eave, 'hipped'))        # south-east corner
    p.append(part(s.box(-20.0, 22.0, 10.5, 19.5), 0, ridge - 1, ridge - 1 - eave, 'hipped'))  # south middle
    p.append(part(s.box(-20.0, 22.0, 19.5, 24.6), 0, eave))                                # its flat back strip
    # The middle range between the two courts, and the glass lantern at its south end.
    p.append(part(s.box(-7.0, 10.5, -14.5, 6.0), 0, ridge, ridge - eave, 'hipped'))
    p.append(part(s.box(-7.0, 10.5, 6.0, 19.5), 0, eave))
    p.append(part(s.box(-5.5, 9.0, 7.0, 18.5), eave, eave + 2.5, 2.5, 'gabled'))
    # The courts: the west one under the glass roof of 2000, the east one with a low roof in it.
    p.append(part(s.box(-24.2, -7.0, -14.5, 10.5), 0, 15.0))
    p.append(part(s.box(10.5, 24.2, -9.8, 10.5), 0, 5.0))
    # The central bay with the caryatids, 2 m proud, and its pediment and cross roof running back to the ridge.
    p.append(part(s.box(-10.3, 10.0, -27.3, -25.3), 0, eave + 1.0))
    p.append(part(s.box(-7.5, 7.5, -27.3, -7.0), eave, 25.0, 25.0 - eave - 0.5, 'gabled'))
    p.append(part(s.box(-0.8, 0.8, -27.0, -25.4), 25.0, 26.5, 1.5, 'pyramidal'))
    # The corner pavilions on Kaivokatu, each under a gable facing north.
    for a0, a1 in ((-38.6, -30.5), (29.9, 38.4)):
        p.append(part(s.box(a0, a1, -25.8, -24.5), 0, eave))
        p.append(part(s.box(a0, a1, -25.8, -12.0), eave - 0.5, 22.5, 3.5, 'gabled'))
    # The two small half-round stair porches on the south front.
    for a in (-19.0, 19.2):
        p.append(part(s.circle(a, 24.5, 1.9, 16), 0, 4.0))
    # Its mark: the Kaivokatu front, the pediment over the centre and a gable at each end.
    mark = ['.....#.....',
            '....###....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the railway square, looking south at the facade.
    return {'o': OUTLINE, 'p': p, 'v': 177.5, 'g': mark}
