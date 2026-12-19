"""Louvre-Lens, 99 rue Paul Bert, Lens (SANAA: Kazuyo Sejima and Ryue Nishizawa, with Imrey Culbert; opened 2012).

A chain of five single-storey boxes, 360 m from end to end, laid on the old pithead of colliery 9, each joined to the
next only at a corner and turned a little from it: from west to east La Scène (the auditorium), the temporary
exhibition gallery, the square glass entrance hall in the middle, the Galerie du Temps (120 m long, walls of polished
aluminium) and the Pavillon de verre. Roofs are flat, the galleries' with rows of skylights. A dark-roofed service
block stands at the hall's south-east corner, against the west end of the Galerie du Temps.

Sources: OpenStreetMap (ways 194620910 to 194620916, traced from the French cadastre of 2012, each volume named), which
the Esri World Imagery aerial photograph matches edge for edge, so the outlines are used as they are; the Mérimée
record ACR0001812 (main building 360 m long, glazed façades 6 m high, all five volumes on one level above one
basement); the museum's own page (the building never rises above six metres while following the gentle slope of the
ground); Domus and Wallpaper (Galerie du Temps 120 m long). Wikimedia Commons could not be read (rate limited), so
the heights rest on the published figures and the aerial photograph alone.

Published: the 360 m length, the 120 m gallery and the 6 m maximum, given to all five volumes (the aerial photograph
shows no fly tower over La Scène, only a flat dark roof). Estimated: the Pavillon de verre at 5.5 m and the service
block at 4.5 m. The floors follow the slope of the site; the model stands every volume on level ground. Left out: the
separate administration building 160 m south-west and the round restaurant in the park, neither part of the chain.
No metre frame is used: every part is a mapped outline in [lon, lat]. The chain runs a little north of east (the
Galerie du Temps at bearing 83); the pin lies inside the entrance hall.
"""

HALL = [[2.803841, 50.431023], [2.803848, 50.43099], [2.803873, 50.430879], [2.803896, 50.430777], [2.803948, 50.430489],
        [2.804196, 50.430513], [2.804455, 50.430538], [2.804702, 50.430556], [2.804749, 50.430559], [2.804907, 50.430568],
        [2.804862, 50.430762], [2.804848, 50.430839], [2.804828, 50.430951], [2.804802, 50.431091], [2.804508, 50.431059],
        [2.804229, 50.431038], [2.803995, 50.431029], [2.803841, 50.431023]]
TEMPORARY = [[2.802762, 50.43116], [2.802753, 50.431022], [2.802979, 50.431013], [2.803279, 50.431009], [2.803523, 50.431012],
             [2.803841, 50.431023], [2.803995, 50.431029], [2.80399, 50.431068], [2.803969, 50.431242], [2.803715, 50.431233],
             [2.803313, 50.431227], [2.80277, 50.431235], [2.802762, 50.43116]]
GALERIE_DU_TEMPS = [[2.804799, 50.43032], [2.805274, 50.430346], [2.80553, 50.430363], [2.806059, 50.430405],
                    [2.806512, 50.430449], [2.806479, 50.430566], [2.806475, 50.430597], [2.806463, 50.430688],
                    [2.805861, 50.430632], [2.805304, 50.430591], [2.804907, 50.430568], [2.804749, 50.430559],
                    [2.80479, 50.430376], [2.804799, 50.43032]]
SERVICE = [[2.80479, 50.430376], [2.804452, 50.430344], [2.804454, 50.430338], [2.804468, 50.430286], [2.804477, 50.430254],
           [2.80449, 50.43021], [2.804495, 50.430191], [2.804569, 50.430199], [2.80482, 50.430226], [2.804799, 50.43032],
           [2.80479, 50.430376]]
PAVILLON_DE_VERRE = [[2.806475, 50.430597], [2.807155, 50.430607], [2.807147, 50.430818], [2.806467, 50.430809],
                     [2.806463, 50.430688], [2.806475, 50.430597]]
SCENE = [[2.80277, 50.431235], [2.802778, 50.431362], [2.802182, 50.431384], [2.802126, 50.431386], [2.802106, 50.431184],
         [2.802762, 50.43116], [2.80277, 50.431235]]


def draw(h):
    part = h.part
    p = [
        part(SCENE, 0, 6.0),
        part(TEMPORARY, 0, 6.0),
        part(HALL, 0, 6.0),
        part(GALERIE_DU_TEMPS, 0, 6.0),
        part(PAVILLON_DE_VERRE, 0, 5.5),
        part(SERVICE, 0, 4.5),
    ]
    outline = [SCENE, TEMPORARY, HALL, GALERIE_DU_TEMPS, PAVILLON_DE_VERRE, SERVICE]
    # Its mark on the map: the plan, five boxes touching at their corners, stepping down from west to east.
    mark = ['##.........',
            '#####......',
            '...###.....',
            '...###...##',
            '....######.']
    # Seen from the park to the north, where visitors arrive: the camera looks a little east of south.
    return {'o': outline, 'p': p, 'v': 173, 'g': mark}
