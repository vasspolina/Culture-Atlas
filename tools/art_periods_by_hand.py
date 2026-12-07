"""Spaces the rules of tools/build_art_periods.py cannot read, read by hand on 7 Dec 2026.

The user, 7 Dec 2026, on a funder's "What art it backs" row that ended "Not stated. 1 museum: ACMI / the atlas does not
yet say what these show": "looks like slop or undeveloped feature". 188 spaces had first words the rules do not parse
("A museum of screen culture", "Villa at Hroznová 14", "National museum devoted to Pablo Picasso"), so each was read here,
once, by its own record.

Each entry is  id: (what it shows, words of the sentence that says so).  What it shows is a field key or a list of period
keys, as in the builder. The second value picks the sentence kept as `q`: the first sentence of the record that holds
those words, or the record's first sentence when it is None. tests/art-periods.test.mjs still fails if that sentence
leaves the record, and the builder stops if the words are no longer found.

How they were read:
  - a house or flat kept for its architect or its design is design ("Design, craft and architecture");
  - a museum of one artist takes the period that artist worked in (Van Gogh the 1800s, Picasso modern art);
  - a national, provincial or city museum, a memorial, a base hut or a museum of a people or a regime is history;
  - a period is given only where a sentence of the record names it, the artist or a dated work.
A space the rules can read is never taken from here: the rules run first. A space left out of both (its record says too
little) stays unread, and the page leaves it out of the row.
"""

D, H, S, M, P, A = 'design', 'history', 'science', 'mixed', 'performing', 'art'

BY_HAND = {
    # ---- Art museums and art spaces ----
    'staatliche-museen-zu-berlin': ('all', 'They cover European and non-European art'),
    'getty-center-los-angeles': (A, None),
    'gallerie-d-italia': (['old', 'c19'], ['18th-century Venetian art', '19th-century route']),
    'louvre-lens': ('all', 'It has no collection of its own'),
    'musei-capitolini': (['ancient', 'old'], 'It has sculpture and finds'),
    'musee-marmottan-monet': (['c19'], 'It has about a hundred works by Monet'),
    'chateau-de-chantilly-musee-conde': (['old'], "It has Raphael's"),
    'musee-des-augustins': (['old', 'c19', 'modern'], 'Works run from the medieval period'),
    'brukenthal-national-museum': (A, None),
    'dumbarton-oaks': (['ancient', 'old'], 'pre-Columbian art and Byzantine studies'),
    'galleria-dell-accademia-di-firenze': (['old'], "Michelangelo's David"),
    'gallerie-estensi': (A, None),
    'zeugma-mosaic-museum': (['ancient'], 'Holds finds from Zeugma'),
    'sudan-national-museum': (['ancient'], 'The collection ran from the Paleolithic'),
    'nara-national-museum': (A, 'Buddhist Sculpture Hall'),
    'museu-afro-brasil-emanoel-araujo': (A, 'works by Black artists'),
    'hampton-university-museum': (A, 'African and African American art'),
    'fundação-bienal-de-são-paulo-são-paulo': (A, None),
    'hangar-barcelona': (A, None),
    'whw-galerija-nova-zagreb': (A, None),
    'the-muse-multi-studios': (A, None),
    'casa-tres-patios-medellin': (A, 'has offered artists'),
    'fundació-antoni-tàpies-barcelona': (['modern', 'contemporary'], 'modern and contemporary art'),
    # One artist's museum, house or studio.
    'van-gogh-museum-amsterdam': (['c19'], None),
    'musee-rodin': (['c19', 'modern'], None),
    'munchs-hus': (['c19', 'modern'], None),
    'musee-national-picasso-paris': (['modern'], None),
    'museu-picasso-de-barcelona': (['modern'], None),
    'salvador-dali-museum': (['modern'], None),
    'mas-miro': (['modern'], None),
    'josef-albers-museum-quadrat': (['modern'], 'It has the Albers collection'),
    'georg-kolbe-museum': (['modern'], None),
    'vigeland-museum': (['modern'], None),
    'museo-nivola': (['modern'], None),
    'fondation-hartung-bergman': (['modern'], None),
    'rothko-chapel': (['modern'], 'Rothko finished the 14 murals in 1967'),
    'the-andy-warhol-museum': (['modern', 'contemporary'], None),
    'atelier-volten': (['modern', 'contemporary'], None),

    # ---- Several art forms ----
    'la-friche-la-belle-de-mai': (M, None), 'salt-galata-istanbul': (M, None), 'azkuna-zentroa-bilbao': (M, None),
    'slought-philadelphia': (M, None), 'la-casa-encendida-madrid': (M, None), 'sesc-são-paulo-são-paulo': (M, None),
    'am-qattan-foundation-ramallah': (M, None), 'new-holland-island-st-petersburg': (M, None),
    'fabrika-centre-for-creative-industries-moscow': (M, None), 'ok16-cultural-hub-minsk': (M, None), 'izolyatsia': (M, None),
    'fondazione-giorgio-cini': (M, 'art history, music, theatre and literature'),
    'bodo2024-european-capital-of-culture': (M, None), 'le-centquatre-paris': (M, None),
    'parc-de-la-villette-eppghv': (M, None), 'factory-international': (M, None),

    # ---- Music, theatre and dance ----
    'opernhaus-zurich': (P, None), 'tonhalle-orchester-zurich': (P, None),
    'brisbane-festival-brisbane': (P, 'performances'), 'ravello-festival-fondazione-ravello': (P, None),

    # ---- Photography and film; books ----
    'acmi': ('photo', None), 's-ries-mania-lille': ('photo', None), 'sek-studio': ('photo', None),
    'foreign-languages-publishing-house': ('books', None),

    # ---- Design, craft and architecture: houses, flats and studios kept for their architect or their design ----
    **{k: (D, None) for k in '''margarete-schutte-lihotzky-zentrum haus-wittgenstein-bulgarian-cultural-institute domenig-steinhaus
        arthur-erickson-house-and-garden bata-villa-thomas-bata-foundation villa-stiassni brummel-house-adolf-loos-in-pilsen
        jurkovic-villa semler-residence bauer-villa villa-muller hvittrask muuratsalo-experimental-house villa-mairea
        appartement-temoin-perret maison-louis-carre appartement-atelier-le-corbusier villa-savoye villa-cavrois
        cap-moderne-villa-e-1027-and-le-cabanon van-doesburghuis haus-am-horn haus-hohe-pappeln
        haus-ungers-ungers-archiv-fur-architekturwissenschaft mayhaus weissenhofmuseum-im-haus-le-corbusier villa-esche
        hohenhof-osthaus-museum-hagen cultuurhuis-bergeijk casa-das-marinhas plecnik-house haus-duldeck-rudolf-steiner-archiv
        la-pedrera-casa-mila museo-casa-botines-gaudi casa-bloc-museum-apartment casa-broner ein-haus-woba villa-le-lac
        museum-het-schip sonneveld-house jachthuis-sint-hubertus van-doesburg-rinsemahuis cuypershuis huis-jan-de-jong
        huis-van-zessen van-schijndel-house takaezu-studio the-frank-lloyd-wright-house-in-ebsworth-park
        fay-and-gus-jones-house edith-farnsworth-house marcel-breuer-house-at-pocantico sunnylands frank-lloyd-wright-trust
        turn-end mingei-international-museum'''.split()},

    # ---- Science and nature ----
    'mus-e-de-la-chasse-et-de-la-nature': (S, None), 'smithsonian-air-and-space-washington': (S, None),
    'origins-centre-johannesburg': (S, None), 'deutsches-hygiene-museum': (S, None), 'mutter-museum': (S, None),
    'museo-nazionale-della-scienza-e-della-tecnologia-leonardo-da-vinci': (S, None),

    # ---- History and heritage ----
    **{k: (H, None) for k in '''te-papa musée-des-civilisations-noires-dakar museum-of-free-belarus-warsaw
        kaesong-koryo-museum-kaesong mus-e-national-de-guin-e-sandervalia-conakry museo-nacional-del-ecuador-muna-quito
        jewish-museum-and-tolerance-center-moscow ddr-museum-berlin nairobi-national-museum
        lugar-de-la-memoria-la-tolerancia-y-la-inclusion-social-lum museo-de-la-memoria-y-los-derechos-humanos
        central-lenin-museum liu-manor-museum-rent-collection-courtyard muhba-bon-pastor korea-stamp-museum
        mangyongdae-revolutionary-museum party-founding-museum defense-revolution-museum north-korea-peace-museum
        angkor-panorama-museum patriot-park house-of-terror-terror-haza joseph-stalin-museum museum-of-pki-treachery
        military-museum-of-the-chinese-people-s-revolution museo-de-la-revolucion-democratica-y-cultural
        africamuseum-royal-museum-for-central-africa wereldmuseum-amsterdam-former-tropenmuseum
        an-tkabir-ataturk-mausoleum-and-museum defence-services-museum drug-elimination-museum mucem
        national-museum-of-the-american-indian national-museum-of-australia museum-aan-de-stroom-mas weltmuseum-wien
        wa-museum-boola-bardip-perth port-lockroy-bransfield-house wordie-house-winter-island scotts-discovery-hut-hut-point
        scotts-terra-nova-hut-cape-evans mawsons-huts-cape-denison esperanza-base-museum ajtte-jokkmokk nanjing-museum
        chateau-de-fontainebleau apartheid-museum autry-museum-of-the-american-west reiss-engelhorn-museen
        hubei-provincial-museum zhejiang-museum suzhou-museum dunhuang-academy msheireb-museums etihad-museum
        anu-museum-of-the-jewish-people hagia-sophia-grand-mosque constitution-hill patronato-de-la-alhambra-y-generalife
        national-museum-prague national-museum-of-ghana-accra'''.split()},
}
