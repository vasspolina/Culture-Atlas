"""GRASSI Museum, Johannisplatz 5-11, Leipzig (Carl William Zweck and Hans Voigt, under Hubert Ritter, 1925 to 1929;
restored 2001 to 2005). One building for three museums: Völkerkunde, Angewandte Kunst and Musikinstrumente; the whole
complex is drawn here.

OpenStreetMap outlines the building well (relation 4746 "Grassimuseum", wikidata Q1543522): one outer ring and four
courts, kept here as mapped (copied below). It gives no heights beyond "3 levels, hipped roof". The massing is read off
photographs on Wikimedia Commons: the front from Johannisplatz ("Leipzig-Grassi-Museen.jpg"), the front court looking
east and west ("Grassimuseum.jpg", "Grassimuseum Leipzig 2024 Innenhof vorn.jpg"), the second court
("Grassimuseum-zweiterInnenhof.jpg", "Leipzig - Grassimuseum 05 ies.jpg"), the Täubchenweg front and the finial. From
Johannisplatz: a one-storey stone entrance screen with five arches between two-storey corner pavilions under steep
hipped roofs; behind the front court, the main cross wing, three storeys under a tall hipped roof with a lantern and the
gilded finial on its ridge; behind that, on the second court, the tall flat-topped staircase block with its strips of
window; the rest is three-storey wings under low roofs round three further courts. No published heights were found;
all are estimates from the photographs, scaled by the mapped widths: screen 9.5 m, front-court wings 12 m to the eaves
and 16 m to the ridge, pavilions 12.5 m and 19 m, main wing 18.5 m and 24.5 m, lantern 27 m, finial tip about 33.5 m,
staircase block 23.5 m, outer wings 16.5 m and 19.5 m.

`along` runs from Johannisplatz east-south-east down the axis of the courts (bearing 110); `out` runs south-south-west,
towards Prager Strasse; negative out is the Täubchenweg side. The entrance screen's front is at along = 0, the front
court lies between along 8 and 71, the main wing between along 70 and 86.
"""

OUTER = [[12.3888933, 51.3363943], [12.3878144, 51.3368952], [12.3879915, 51.3371108], [12.3873163, 51.3372797],
         [12.3872541, 51.3372953], [12.3871761, 51.3373148], [12.3871649, 51.3372923], [12.3869621, 51.3373381],
         [12.3870631, 51.3375077], [12.3871436, 51.3374912], [12.3871726, 51.3375425], [12.3872025, 51.3375955],
         [12.3872137, 51.3376154], [12.387236, 51.3376533], [12.3872638, 51.3377004], [12.3872904, 51.3377457],
         [12.3872129, 51.3377609], [12.3873073, 51.3379263], [12.3875015, 51.3378796], [12.3874956, 51.3378653],
         [12.3884016, 51.3376408], [12.3885281, 51.3378458], [12.389616, 51.3376911], [12.3894283, 51.3373828],
         [12.3894556, 51.3373762], [12.389232, 51.3370604], [12.3888508, 51.3365657], [12.389004, 51.3364898],
         [12.3888933, 51.3363943]]
COURTS = [
    # the front court
    [[12.3872339, 51.3374268], [12.3880466, 51.3372262], [12.3881092, 51.3373126], [12.38816, 51.3373828],
     [12.3882082, 51.3374484], [12.3882758, 51.3375403], [12.3874212, 51.3377506], [12.3873901, 51.3376962],
     [12.3873287, 51.3375887], [12.3872583, 51.3374684], [12.3872339, 51.3374268]],
    # the south court, on Prager Strasse
    [[12.3881631, 51.3368821], [12.388703, 51.3366419], [12.3888372, 51.3368156], [12.388261, 51.3370009],
     [12.3881631, 51.3368821]],
    # the north-east court, on Täubchenweg
    [[12.3886633, 51.3375889], [12.3892845, 51.3374351], [12.3893962, 51.3376121], [12.3887377, 51.337702],
     [12.3886633, 51.3375889]],
    # the second court, behind the main wing, with the staircase block standing into it
    [[12.3882088, 51.3371606], [12.3889264, 51.3369347], [12.3890532, 51.3371136], [12.389197, 51.3373143],
     [12.3884648, 51.3375025], [12.388394, 51.337397], [12.3885316, 51.3373558], [12.3884839, 51.3372905],
     [12.3884344, 51.3372257], [12.3882888, 51.3372655], [12.3882088, 51.3371606]],
]


def draw(h):
    s = h.site(110, 51.337618, 12.387218)
    part = h.part
    outline = [OUTER] + COURTS
    p = []
    # The entrance screen on Johannisplatz: one storey of stone arches, lower than the wings either side.
    p.append(part(s.ring([(0, -17.0), (8.3, -17.0), (8.3, 17.0), (0, 17.0)]), 0, 9.5))
    # The two corner pavilions either side of it, under steep hipped roofs.
    p.append(part(s.ring([(-5.9, 17.0), (12, 17.0), (12, 35.4), (-6.0, 35.4)]), 0, 19.0, 6.5, 'hipped'))
    p.append(part(s.ring([(-5.7, -34.3), (12, -34.3), (12, -17.0), (-5.8, -17.0)]), 0, 19.0, 6.5, 'hipped'))
    # The two-storey wings along the front court.
    p.append(part(s.ring([(12, 19.7), (69.0, 21.3), (69.9, 33.1), (12, 32.9)]), 0, 16.0, 4.0, 'hipped'))
    p.append(part(s.ring([(12, -32.4), (76.5, -30.5), (72.1, -17.0), (12, -18.6)]), 0, 16.0, 4.0, 'hipped'))
    # The main wing across the head of the court, slightly skewed as mapped, under its tall hipped roof.
    p.append(part(s.ring([(68.6, 35.0), (81.3, 35.0), (86.4, -31.0), (73.3, -31.0)]), 0, 24.5, 6.0, 'hipped'))
    # The lantern on its ridge and the gilded finial on the lantern.
    p.append(part(s.box(74.0, 81.0, -2.0, 5.0), 20.0, 27.0))
    p.append(part(s.box(76.3, 78.7, 0.3, 2.7), 27.0, 28.5))
    p.append(part(s.box(76.5, 78.5, 0.5, 2.5), 28.5, 33.5, 5.0, 'pyramidal'))
    # The staircase block behind the lantern, standing into the second court, flat-topped above the wings.
    p.append(part(s.ring([(80.0, -5.0), (95.9, -3.8), (94.5, 12.1), (80.0, 11.2)]), 0, 23.5))
    # The three-storey wings round the other three courts, under low roofs.
    def wing(pts):
        p.append(part(s.ring(pts), 0, 19.5, 3.0, 'hipped'))
    wing([(77.0, -55.0), (154.0, -64.7), (154.2, -51.4), (96.2, -44.9), (77.0, -44.9)])     # on Täubchenweg
    wing([(77.0, -45.0), (96.0, -45.0), (96.0, -17.5), (77.0, -17.5)])                       # its west end
    wing([(85.5, -31.0), (142.1, -30.0), (140.9, -15.3), (85.9, -17.5)])                     # between courts 2 and 4
    wing([(141.0, -65.0), (154.0, -64.7), (155.3, -16.0), (140.9, -16.0)])                   # east, north half
    wing([(139.2, -16.5), (155.3, -16.5), (152.9, 10.5), (146.8, 71.3), (134.3, 71.0), (137.7, 30.9)])  # east, south half
    wing([(82.2, 24.3), (137.7, 30.9), (136.4, 45.4), (91.7, 39.8), (82.2, 39.0)])           # between courts 2 and 3
    wing([(68.6, 34.6), (92.0, 36.0), (89.8, 57.0), (66.5, 61.5)])                           # west of court 3
    wing([(66.5, 61.5), (89.8, 54.5), (134.3, 66.8), (146.8, 71.3), (159.7, 75.6), (156.1, 88.2)])  # on Prager Strasse
    # Its mark: the front from Johannisplatz, the finial and lantern over the low arched screen between the pavilions.
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '....###....',
            '.###.#.###.',
            '#####.#####',
            '##.##.##.##',
            '##.#####.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Johannisplatz, as in the photographs: the camera looks east-south-east at the entrance screen.
    return {'o': outline, 'p': p, 'v': 110, 'g': mark}
