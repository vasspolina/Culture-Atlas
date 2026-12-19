"""Hamburger Bahnhof - Nationalgalerie der Gegenwart, Invalidenstrasse 50-51, Berlin (station building Friedrich
Neuhaus and Ferdinand Wilhelm Holz, 1846-47; exhibition hall behind it 1905-06; the two wings to the street 1911-16;
the extension east of the hall Josef Paul Kleihues, 1990-96).

The late-classical front faces south-south-east across a forecourt (the Ehrenhof) to Invalidenstrasse: a central block
with two tall arched portals and six arched windows above them, between two square towers with arcaded belvederes,
and three-storey ranges either side; two lower wings run forward from the ends of the front range to the street.
Behind the front range stands the 1906 hall, a nave on iron arches under a curved roof with a ridge skylight and lower
side bays; east of it, the 80 m Kleihues hall, a long dark flat-roofed shed that ends to the north in a tall stone slab.
The Rieckhallen (the long shed 90 m to the west, joined by a bridge) are a separate building and are left out.

OpenStreetMap maps the plan well, in four ways (the station with its hall, the west and east wings, the Kleihues hall),
but stands them all at two storeys. The outline is taken from those four ways (fetched from the OpenStreetMap API,
December 2026) and the parts follow them to within half a metre; the heights are new.

Sources: Wikipedia (de), "Hamburger Bahnhof - Nationalgalerie der Gegenwart" and "Berlin Hamburger Bahnhof", for the
dates and the published length of the Kleihues extension, 80 m (here 83 m along its mapped outline). Photographs on
Wikimedia Commons: the front from the forecourt and from the garden walk ("Berlin-Hamburger Bahnhof-02/04/06-2016-gje",
"Front of Hamburger Bahnhof 01", "Exterior of the Hamburger Bahnhof (Berlin) 01"), the back from across the canal
("Berlin Hamburger Bahnhof Rueckseite", showing the Kleihues hall, its end slab and the glazed arched gable of the old
hall), and the inside of the old hall ("Hamburger Bahnhof (3868276696)"). No heights are published; all are estimated
from the front photographs, scaled by the mapped width of the central block between the towers (18.1 m): the front
range 18 m to the cornice, the central block 20 m, the towers 26 m with the belvedere from 21 m; the street wings
15 m and the links between them and the front range 13 m (they read lower than the front range in the photographs);
the Kleihues hall 13.5 m and its end slab 17.5 m (from the view across the canal); the old hall's nave 12 m to the
eaves and 19 m at the crown, its side bays 9 m (from the inside view and the back view; the roughest figures here).

`along` runs east-north-east, with the front (bearing 59 degrees); `out` runs south-south-east, from the hall towards
the forecourt and the street. The front face of the station stands at out = 19; the hall runs back to out = -76, the
Kleihues hall to out = -91; the street wings reach Invalidenstrasse at out = 94.
"""

MAIN = [[13.3717924, 52.5284383], [13.3715487, 52.5286818], [13.3715559, 52.5286844], [13.3714851, 52.5287551],
        [13.3714586, 52.5287815], [13.3714556, 52.5287804], [13.3712762, 52.5289596], [13.3716631, 52.5291029],
        [13.3718186, 52.5289476], [13.3718112, 52.5289448], [13.3718214, 52.5289346], [13.371931, 52.5288252],
        [13.3719378, 52.5288277], [13.3721843, 52.5285814], [13.372177, 52.5285787], [13.3722708, 52.528485],
        [13.372197, 52.5284576], [13.3723126, 52.5283421], [13.3722487, 52.5283184], [13.3722048, 52.5283022],
        [13.3721569, 52.5282845], [13.3720844, 52.5282576], [13.3719721, 52.5283698], [13.3718993, 52.5283428],
        [13.3718006, 52.5284413], [13.3717924, 52.5284383]]
WEST = [[13.3720844, 52.5282576], [13.3720897, 52.5282522], [13.3720282, 52.5282295], [13.3720215, 52.5282361],
        [13.371807, 52.5281566], [13.3719334, 52.5280303], [13.37199, 52.5280513], [13.3720197, 52.5280216],
        [13.3720354, 52.5280059], [13.3720431, 52.5280087], [13.372114, 52.5279379], [13.3721065, 52.5279351],
        [13.3723736, 52.5276682], [13.3723799, 52.5276705], [13.3724494, 52.527601], [13.3723203, 52.5275532],
        [13.3721999, 52.5275086], [13.3721289, 52.5275795], [13.3721363, 52.5275822], [13.37187, 52.5278482],
        [13.3718626, 52.5278455], [13.3717924, 52.5279156], [13.3718006, 52.5279187], [13.3717549, 52.5279643],
        [13.371811, 52.5279851], [13.3716838, 52.5281121], [13.3716776, 52.5281098], [13.3714688, 52.5283184],
        [13.3717924, 52.5284383], [13.3718006, 52.5284413], [13.3718993, 52.5283428], [13.3719721, 52.5283698],
        [13.3720844, 52.5282576]]
EAST = [[13.3723126, 52.5283421], [13.372197, 52.5284576], [13.3722708, 52.528485], [13.372177, 52.5285787],
        [13.3721843, 52.5285814], [13.3723248, 52.5286334], [13.372505, 52.5287002], [13.3727133, 52.528492],
        [13.3727029, 52.5284882], [13.3728297, 52.5283616], [13.3728883, 52.5283833], [13.3729341, 52.5283375],
        [13.3729424, 52.5283405], [13.3730124, 52.5282706], [13.3730044, 52.5282676], [13.3732728, 52.5279995],
        [13.3732799, 52.5280021], [13.3733491, 52.527933], [13.3732201, 52.5278852], [13.3730982, 52.52784],
        [13.3730277, 52.5279104], [13.373034, 52.5279127], [13.372767, 52.5281795], [13.3727599, 52.5281768],
        [13.3726909, 52.5282458], [13.3727006, 52.5282494], [13.3726817, 52.5282683], [13.3726535, 52.5282964],
        [13.372711, 52.5283178], [13.3725852, 52.5284435], [13.3723713, 52.5283643], [13.372377, 52.5283586],
        [13.372318, 52.5283367], [13.3723126, 52.5283421]]
KLEIHUES = [[13.3723045, 52.5286537], [13.3723248, 52.5286334], [13.3721843, 52.5285814], [13.3719378, 52.5288277],
            [13.371931, 52.5288252], [13.3718214, 52.5289346], [13.3718547, 52.5289469], [13.3715748, 52.5292273],
            [13.3717391, 52.5292879], [13.3723539, 52.528672], [13.3723045, 52.5286537]]


def draw(h):
    s = h.site(59)
    part = h.part
    box = s.box
    p = []
    # The front range, three storeys and an attic, 82 m across and 27 m deep, flat-roofed behind its cornice.
    p.append(part(box(-40.1, -14.4, -8.4, 18.9), 0, 18.0))
    p.append(part(box(-14.4, 16.5, -8.4, 19.0), 0, 18.0))
    p.append(part(box(16.5, 42.0, -8.5, 18.7), 0, 18.0))
    # The central block between the towers, with the two portals and the six arched windows, a storey taller.
    p.append(part(box(-7.8, 10.3, 4.4, 19.0), 18.0, 20.0))
    # The two towers: plain shafts, then the arcaded belvedere under a projecting cornice.
    for a0, a1 in ((-13.0, -7.8), (10.3, 15.5)):
        p.append(part(box(a0, a1, 14.5, 19.7), 0, 21.0))
        p.append(part(box(a0 + 0.2, a1 - 0.2, 14.7, 19.5), 21.0, 25.4))
        p.append(part(box(a0 - 0.3, a1 + 0.3, 14.2, 20.0), 25.4, 26.0))
    # The links between the front range and the street wings.
    p.append(part(box(-39.4, -29.7, 18.9, 35.5), 0, 13.0))
    p.append(part(box(31.9, 41.4, 18.7, 35.1), 0, 13.0))
    # The two wings of 1911-16 down to Invalidenstrasse, either side of the forecourt, with their end pavilions.
    p.append(part(box(-43.8, -24.8, 35.4, 85.3), 0, 15.0))
    p.append(part(box(-44.1, -24.3, 85.3, 94.4), 0, 15.6))
    p.append(part(box(27.4, 46.3, 35.1, 85.1), 0, 15.0))
    p.append(part(box(27.0, 47.0, 85.1, 94.2), 0, 15.6))
    # The hall of 1906: lower side bays, and the nave on iron arches under its curved roof with a ridge skylight.
    p.append(part(box(-14.5, 16.3, -76.3, -8.4), 0, 9.0))
    p.append(part(box(-10.0, 11.8, -76.3, -8.4), 0, 19.0, 7.0, 'round'))
    p.append(part(box(-1.5, 3.3, -72.0, -12.0), 18.2, 19.6))
    # The Kleihues hall along the east side of the old hall, and the stone slab that closes its north end.
    p.append(part(box(16.4, 31.6, -89.4, -8.5), 0, 13.5))
    p.append(part(box(18.2, 31.6, -91.4, -89.4), 0, 17.5))
    # Its mark: the central block between the two belvedere towers, the six windows and the two arched portals.
    mark = ['.##.....##.',
            '.##.....##.',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '###########',
            '###.###.###',
            '##...#...##',
            '##...#...##',
            '###########']
    # Looking north-north-west up the forecourt at the front between the towers.
    return {'o': [MAIN, WEST, EAST, KLEIHUES], 'p': p, 'v': 329, 'g': mark}
