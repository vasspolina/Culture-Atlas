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


# ---- Art spaces the rules read as art but cannot date ----
# The user, 7 Dec 2026: "fix the Period not stated ones too". 515 art spaces had no period. Each record was read
# whole on 7 Dec 2026 and given the periods a sentence of it names: a period or century, dated works, or artists
# whose working years are well known. A building, a founding date or a donor never counts. Where the record names
# nothing, the space stays undated: the famous ones among them (the Louvre, the Met, the National Gallery) need a
# sentence about their collection in the record first. Some spaces that are not art museums (festivals, troupes,
# film studios) get their field here too. Each entry: id: (periods or field, words of the sentence kept).
PERIODS_BY_HAND = {
    '1-shanthiroad-bengaluru': (['contemporary'], ['Art space with a gallery and artist residencies at 1 Shanthi Road']),  # Gallery with artist residencies, current work
    '32-east-ugandan-arts-trust-kampala': (['contemporary'], ['artist residencies (over 100 artists hosted)']),  # Runs artist residencies for current artists.
    '421-arts-campus-formerly-warehouse421-abu-dhabi': (['contemporary'], ['independent platform for emerging artists and creative practitioners']),  # Describes itself as a platform for emerging artists.
    'a4-arts-foundation-cape-town': (['contemporary'], ['Runs exhibitions, a residency programme, a library residency']),  # residency programme for artists shows current work
    'adachi-museum-of-art': (['modern', 'contemporary'], ['with about 120 by Yokoyama Taikan at its core', "Also on show: contemporary Japanese paintings, children's picture books"]),  # Taikan core collection plus contemporary Japanese paintings.
    'african-artists-foundation-lagos': (['contemporary'], ['Its itinerant residency and exhibition series "Dig Where You Stand"']),  # itinerant residency and current exhibition series
    'aichi-triennale-nagoya': (['contemporary'], ['2025 showed 62 artists and groups and drew 524,069 visitors']),  # Triennial festival of current artists and groups.
    'akureyri-art-museum': (['contemporary'], ['the museum also runs an artist residency']),  # Runs an artist residency and performance festival.
    'al-riwaq-art-space-manama': (['contemporary'], ['residencies (the Application 001 pilot) and the Majal 1.0']),  # runs artist residencies and design incubation
    'alternative-space-loop-seoul': (['contemporary'], ['shows chosen through an annual international open call', '2026 shows include Yunjoo Kwak, "The Chronicle of Boost Barracks"']),  # Open-call shows of living artists.
    'alula-arts-cultural-oasis': (['contemporary'], ['permanent desert works by Ahmed Mater, Manal Al Dowayan', 'the Desert X AlUla biennial, first held in 2020']),  # Desert works by living artists and a biennial.
    'ambasada-kultury-berlin': (['contemporary'], ['Hosted one-month residencies in Berlin for artists and curators']),  # hosted residencies for artists and curators
    'amon-carter-museum': (['c19', 'modern'], ['over 400 works by Frederic Remington and Charles M.']),  # Remington and Russell, working about 1880 to 1925
    'antarctic-biennale': (['contemporary'], ['Artists on board included Tomás Saraceno, Julian Charrière', 'An open call for artists under 35']),  # Biennale of living artists such as Saraceno.
    'aomori-museum-of-art-aomori': (['modern', 'contemporary'], ['displays Marc Chagall\'s backdrop for the ballet "Aleko"', 'Collection and outdoor works: Shiko Munakata, Yoshitomo Nara']),  # Chagall and Munakata modern; Yoshitomo Nara contemporary.
    'apexart-new-york': (['contemporary'], ['four books of essays and a residency programme', 'picks most of its shows by open call']),  # open-call shows and a residency programme
    'arete-foundation-for-arts-and-culture-tripoli': (['contemporary'], ['an annual video art show described as the first of its kind', 'a professionalism workshop for young artists']),  # Video art shows and workshops for young artists.
    'argos-brussels': (['contemporary'], ['to promote the emerging Belgian audiovisual arts scene', 'The collection holds more than 5,000 artist films and videos']),  # Centre for artist film and video since 1989.
    'aros': (['contemporary'], ['Olafur Eliasson\'s circular rooftop walk "Your rainbow panorama"', 'James Turrell\'s skyspace "As Seen Below, The Dome"']),  # Eliasson and Turrell commissions, contemporary works
    'art-gallery-of-hamilton-hamilton': (['old', 'c19'], ['Joey and Toby Tanenbaum gave about 200 19th-century European works', 'agreed to return Verspronck\'s "Portrait of a Lady"']),  # 19th-century European gift and a Verspronck portrait
    'art-gallery-of-south-australia-adelaide': (['contemporary'], ['The gallery runs the Adelaide Biennial of Australian Art (since 1990)']),  # Runs biennial of current Australian art.
    'art-macao-macau': (['modern', 'contemporary'], ['Its full name is "Art Macao: Macao International Art Biennale"', 'Picasso prints at Grand Lisboa Palace, a Cai Guo-Qiang AI show']),  # Biennale of current artists, plus Picasso prints
    'art-metropole-toronto': (['contemporary'], ["exhibits, archives and distributes artists' books and multiples", 'Founded in 1974 by the artist collective General Idea']),  # Artist-run centre for artists’ books since General Idea.
    'artbank-sydney': (['contemporary'], ['buys works from Australian artists in their lifetime']),  # buys work from living Australian artists
    'artipelag': (['contemporary'], ["permanent works named are the rock formation in Bådan and Bigert & Bergström's Solar Egg"]),  # Permanent work by living duo Bigert & Bergström
    'artists-space': (['contemporary'], ['to show emerging and unaffiliated artists', 'Adrian Piper\'s "It\'s Just Art" (1981) and Nan Goldin\'s']),  # Shows emerging artists; Piper, Goldin, Pictures generation.
    'arts-alula-and-desert-x-alula': (['contemporary'], ['Desert X AlUla is the biennial held in AlUla', 'ran from 15 January to 28 February 2026 with 11 artists']),  # Biennial of new site works by current artists.
    'artscience-museum-singapore': (['contemporary'], ['made with the Japanese collective teamLab', "Lawrence Lek's NOX: Confessions of a Machine"]),  # teamLab and Lawrence Lek, current media art
    'artspeak-vancouver': (['contemporary'], ['to exhibit contemporary art and to encourage a dialogue']),  # Mandate states it exhibits contemporary art
    'ashkal-alwan-beirut': (['contemporary'], ['a ten-month, tuition-free course for 10 to 15 international fellows', 'video production grants, a residency, a publishing initiative']),  # Fellowships, residency and grants for current artists.
    'asia-art-archive-hong-kong': (['contemporary'], ['research library and archive that documents recent art histories in Asia', 'It runs exhibitions, artist residencies, publishing']),  # Archive of recent Asian art with residencies.
    'associacao-nucleo-de-arte': (['modern', 'contemporary'], ['among them Bertina Lopes, Malangatana and Alberto Chissano']),  # Members Malangatana, Lopes, Chissano; living artists' workshops
    'audain-art-museum': (['modern'], ['an Indigenous mask collection and a large display of Emily Carr paintings']),  # Emily Carr paintings, early twentieth century.
    'australian-antarctic-arts-fellowship': (['contemporary'], ['A government residency that sends artists and creative professionals']),  # residency fellowship for working artists
    'auto-italia-london': (['contemporary'], ['Artist-run gallery and organisation that commissions work']),  # Artist-run gallery commissioning new work
    'az-museum-anatoly-zverev-museum-moscow': (['modern'], ["It holds Opaleva's Zverev collection, over 1,500 works"]),  # Collection of Anatoly Zverev, postwar Soviet painter.
    'bag-factory-johannesburg': (['contemporary'], ["Artists' studios and gallery with a residency programme"]),  # studios and residencies for working artists
    'bak-utrecht': (['contemporary'], ['a collective, artist-led programme under artistic director Jeanne van Heeswijk']),  # Artist-led programme of current art and research
    'baltimore-museum-of-art': (['modern'], ['the largest public holding of works by Henri Matisse']),  # Holds the largest public collection of Matisse.
    'bampfa-berkeley': (['modern'], ['the artist Hans Hofmann donated 45 paintings and $250,000']),  # Founded on 45 Hans Hofmann paintings.
    'banff-centre-for-arts-and-creativity-banff': (['contemporary'], ['Runs residencies, workshops, leadership courses and the Banff Summer Arts Festival']),  # artist residencies and studios on campus
    'bangkok-kunsthalle': (['contemporary'], ['Korakrit Arunanondchai\'s "nostalgia for unity" (2024)', 'Bas Jan Ader\'s "Bright at Midnight" (to 10 January 2027) and Renato Leotta\'s']),  # Shows of living artists such as Arunanondchai
    'bangladesh-shilpakala-academy': (['contemporary'], ['scholarships and grants for artists, and competitions in fine', 'It hosted the Dhaka Art Summit in 2014, 2018, 2020 and 2023']),  # Grants for artists and Dhaka Art Summit host.
    'barbican-art-gallery-the-curve': (['contemporary'], ['The Curve is a free gallery of site-responsive commissions', 'The current one is by Yuko Mohri until 24 January 2027']),  # New commissions, currently by Yuko Mohri.
    'barnes-foundation': (['c19', 'modern'], ['179 paintings by Renoir and 69 by Cézanne', 'works by Matisse, Picasso, Modigliani and Van Gogh']),  # Renoir and Cézanne, Matisse and Picasso
    'basic-space-dublin': (['contemporary'], ['runs residencies, exhibitions, talks and educational events with artists', 'lack of exhibition space for emerging artists in Dublin']),  # Artist-run residencies and shows for emerging artists.
    'basis-frankfurt': (['contemporary'], ['low-cost workspaces and a support programme for young artists', 'Hessisches Atelierprogramm (HAP), the AIR_Frankfurt and AIR_Offenbach residencies']),  # Studios, young-artist support and residencies.
    'benesse-art-site-naoshima': (['c19', 'contemporary'], ['site-specific works by James Turrell and Walter De Maria', 'Walter De Maria and paintings by Claude Monet']),  # Monet paintings and site-specific Turrell, De Maria works
    'bengal-foundation': (['modern', 'contemporary'], ['opened in 2000 with a solo show by Mohammad Kibria', 'Since 1999 it has run international art camps with nearly 300 artists']),  # Kibria modernism plus art camps with living artists.
    'bienal-de-artes-mediales-de-santiago': (['contemporary'], ['Biennial of media arts in Santiago, run by the', 'among them Iván Navarro\'s "Penumbra" (11 to 26 October)']),  # media arts biennial with living artists
    'bienal-de-la-habana-havana': (['contemporary'], ['organised from the start by the Wifredo Lam Contemporary Art Center', 'The 15th edition had about 400 artists']),  # Biennial of current Latin American and Caribbean art
    'bikini-wax-eps-mexico-city': (['contemporary'], ['Elephant describes a "contemporary art sect" with twelve members', "The members use the space to show other artists' work"]),  # Self-described contemporary art collective space.
    'blak-dot-gallery-melbourne': (['contemporary'], ["Australia's leading gallery for contemporary First Nations art"]),  # self-described gallery of contemporary First Nations art
    'blaxtarlines-kumasi': (['contemporary'], ['Members include Ibrahim Mahama and Bernard Akoi-Jackson']),  # Collective of living artists such as Ibrahim Mahama
    'bonner-kunstverein-bonn': (['contemporary'], ['a studio building with eight subsidised workspaces and an annual Open Studios']),  # Kunstverein with subsidised studios for working artists.
    'bozar-centre-for-fine-arts': (['old', 'c19', 'contemporary'], ['with exhibitions on Berlinde De Bruyckere, John Baldessari and Goya']),  # Shows on Goya and on De Bruyckere, Baldessari.
    'brandywine-museum-of-art': (['modern'], ['especially the Wyeth family of artists', "Kuerner Farm in 2004 and Andrew Wyeth's Studio in 2012"]),  # Wyeth family, N.C. and Andrew, twentieth century
    'britto-arts-trust-dhaka': (['contemporary'], ['a "non-commercial contemporary art environment" (Britto Arts Trust website)']),  # Describes itself as a contemporary art environment
    'buffalo-akg-art-museum': (['c19', 'modern'], ["Albert Bierstadt's The Marina Piccola, Capri (1859)", "Clyfford Still's gift of 31 paintings"]),  # Dated Bierstadt 1859, Picasso 1906, Still gift.
    'bukhara-biennial-bukhara': (['contemporary'], ['with international ones, showed site-specific works']),  # 2025 biennial of site-specific works by living artists
    'bulegoa-zb-bilbao': (['contemporary'], ['an open-call residency for 2027 that offers up to 500 euros']),  # Residencies and artistic projects of current art
    'bundanon': (['modern', 'contemporary'], ['Painter Arthur Boyd and his wife Yvonne Boyd', 'heritage homestead, also an artist residency site, in the Shoalhaven']),  # Arthur Boyd collection plus artist residencies.
    'c-o-berlin-berlin': (['contemporary'], ['the C/O Berlin Talent Award, the After Nature Prize']),  # talent award and prizes for current photographers
    'carnegie-museum-of-art': (['contemporary'], ['the Carnegie International, held every three to five years since 1982']),  # Runs the recurring Carnegie International survey.
    'casa-tres-patios-medellin': (['contemporary'], ['research, Inflexión, CuBO.X, multidisciplinary residencies, exhibitions, gender labs']),  # residencies for artists and current exhibitions
    'catalyst-arts-belfast': (['contemporary'], ['David Shrigley, Ross Sinclair, Phil Collins, Simon Starling']),  # Shows artists born after 1945 like Shrigley.
    'changwon-sculpture-biennale-changwon': (['contemporary'], ['177 works, 47 of them new commissions']),  # Sculpture biennale of living artists, new commissions
    'charleston': (['modern'], ['the artists Vanessa Bell and Duncan Grant at Firle', 'Bell and Grant decorated the walls, doors and furniture']),  # Home decorated by Bloomsbury painters Bell and Grant.
    'chhatrapati-shivaji-maharaj-vastu-sangrahalaya': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['It has about 70,000 objects from the Stone Age to the present', 'finds from Indus Valley excavations and miniature paintings']),  # Objects from the Stone Age to the present.
    'chichu-art-museum': (['modern', 'contemporary'], ["Claude Monet's Water Lilies series shown in natural light", 'James Turrell, with Open Sky, and Walter De Maria']),  # Monet Water Lilies; Turrell and De Maria installations
    'chillida-leku-hernani': (['modern', 'contemporary'], ['devoted to the Basque sculptor Eduardo Chillida (1924 to 2002)']),  # Devoted to Chillida, working about 1948 to 2002
    'cincinnati-art-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['The collection is more than 73,000 works across 6,000 years']),  # collection spans 6,000 years, encyclopaedic
    'circle-art-gallery': (['modern', 'contemporary'], ['Runs a Modern and Contemporary East African art auction']),  # Modern and contemporary East African art auction
    'cit-internationale-des-arts-paris': (['contemporary'], ['Artist residence in Paris with 310 live-in studios']),  # Residence with studios for working artists.
    'clark-art-institute': (['old'], ['with works by Bernini, Andrea della Robbia, Jan van Eyck', 'Parmigianino, Rubens, Jacques-Louis David and Gil de Siloé']),  # Old masters from the Tavitian gift.
    'coaxial-arts-foundation-la': (['contemporary'], ['dedicated to experimental video, sound and performance art']),  # experimental video and performance, residencies
    'constant-brussels': (['contemporary'], ['ground floor holds residencies, workshops and production', 'free software, feminisms, gender, copyright alternatives, science fiction and networked art']),  # Residencies and networked media art practice.
    'contour-biennale-mechelen': (['contemporary'], ['Biennale for moving image in Mechelen, Belgium, with its ticket office', 'The 11th edition, "The Eyes of the Heart and the Soul of the World"']),  # Biennale of current moving-image art.
    'cove-park-argyll-and-bute': (['contemporary'], ["Artists' residency centre at Peaton Hill, Cove, on the Rosneath Peninsula"]),  # residency centre for working artists
    'crawford-art-gallery': (['old', 'c19'], ['among them Antonio Canova casts brought from the Vatican in 1818']),  # Canova casts, sculptor active about 1780 to 1822.
    'cricoteka-krakow': (['modern', 'contemporary'], ['devoted to the director and painter Tadeusz Kantor (1915 to 1990)']),  # Devoted to Kantor, active 1930s to 1990.
    'crocker-art-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['California art from the Gold Rush to the present, Modern and Contemporary', 'included 701 paintings and 1,344 master drawings', 'Glass, Enamels, Ancient Americas, Asian, Photography and Oceanic art']),  # master drawings to contemporary plus Ancient Americas
    'crystal-bridges': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['a permanent collection that spans five centuries of American art']),  # Five centuries of American art.
    'cubitt-london': (['contemporary'], ['Runs 32 artist studios, a non-profit gallery, an 18-month Curatorial Fellowship']),  # Artist-run studios and gallery for current artists.
    'cue-art-foundation-new-york': (['contemporary'], ['In its model artists choose and mentor other artists for solo shows']),  # solo shows of current artists, open call
    'currier-museum-of-art': (['c19', 'modern'], ["The museum names Monet, Picasso, O'Keeffe and Wright among its holdings"]),  # Monet, Picasso, O'Keeffe and Wright named in holdings
    'daadgalerie-berlin': (['contemporary'], ['a residency programme that invites about 20 international artists', 'in 2026 the fellow Lina Lapelytė shows "We Make Years Out of Hours"']),  # Residency programme showing current fellows.
    'dar-jacir-for-art-and-research': (['contemporary'], ['On site: a residency programme begun in 2018', 'Past residents include Coco Fusco, Isabella Hammad, Michael Rakowitz']),  # residency with contemporary artists like Paglen, Rakowitz
    'de-nollen': (['contemporary'], ['withdrew to the dunes in 1980 and cleared the terrain']),  # Van de Wint's total artwork made from 1980.
    'delfina-foundation-london': (['contemporary'], ['Residencies of up to three months, thematic programmes']),  # arts residency for current artists
    'depo-istanbul': (['contemporary'], ['From the 9th International Istanbul Biennial in 2005 it was used']),  # Biennial venue and current critical exhibitions.
    'dhaka-art-summit-dhaka': (['contemporary'], ['Biennial, non-commercial platform for exhibition and research', 'the Samdani Art Award for artists based in Bangladesh']),  # Biennial with commissions and award for current artists.
    'dia-art-foundation-beacon': (['modern', 'contemporary'], ['with artists of the 1960s and 1970s such as Andy Warhol']),  # artists of the 1960s and 1970s
    'dia-chelsea': (['contemporary'], ['two commissions by Lucy Raven, the film Ready Mix (2021)', "Joseph Beuys's 7000 Eichen along West 22nd Street"]),  # Commissions by Lucy Raven and Beuys's 7000 Eichen
    'djerassi-resident-artists-program-woodside': (['contemporary'], ['One-month residencies at no cost for artists']),  # Residency programme for working artists.
    'dk-rozy-st-petersburg': (['contemporary'], ['School of Engaged Art run by the artist collective Chto Delat']),  # Run by the current artist collective Chto Delat.
    'dulwich-picture-gallery-london': (['old'], ['Over 600 old master paintings (the New York Times']),  # over 600 old master paintings
    'eastside-projects': (['contemporary'], ['Artist-led gallery and commissioning organisation in Digbeth, Birmingham']),  # Artist-led gallery commissioning new work
    'echigo-tsumari-art-triennale-tokamachi': (['contemporary'], ['with 312 artworks by 278 artists and groups from 42 countries']),  # Triennale of current artists, 2024 edition.
    'eyebeam-new-york': (['contemporary'], ['Art and technology nonprofit in Brooklyn, with residencies, fellowships']),  # art and technology residencies and fellowships
    'festival-international-des-arts-du-benin-finab': (['contemporary'], ['at the Palais des Congrès in Cotonou, with over 100 African artists', '251 artists as results of the 2025 edition']),  # Festival of current African artists.
    'festspillene-i-nord-norge-harstad': (['contemporary'], ['NOK 170,000 each to two young northern artists for new work']),  # Grants new work by young artists.
    'flutgraben-berlin': (['contemporary'], ['about 50 studios for more than 80 artists', 'The pavilion showed the work of over 30 Gazan artists']),  # artists' studio house and current exhibitions
    'flux-factory-queens': (['contemporary'], ['a residency for about 40 artists a year with affordable studios']),  # Artist residency and new commissions each year
    'fondation-cab-brussels': (['modern', 'contemporary'], ['Non-profit space for minimal and conceptual art at Rue Borrens', 'one of young artists inspired by minimalism']),  # Minimal and conceptual art plus young artists.
    'fondation-louis-vuitton-paris': (['contemporary'], ['a collection with works by Basquiat and Jeff Koons']),  # Basquiat and Koons, post-1970 art
    'fondazione-palazzo-strozzi': (['old', 'contemporary'], ['among them Tracey Emin and Beato Angelico']),  # 2025 shows of Beato Angelico and Tracey Emin
    'fotogalleriet-oslo': (['contemporary'], ['early solo shows for artists such as Ida Ekeblad and Matias Faldbakken']),  # Shows of artists born in the 1970s and 1980s.
    'fragmentos-espacio-de-arte-y-memoria-bogotá': (['c19', 'contemporary'], ['Shows include Francis Alÿs (2020 to 2021), Beatriz González', 'Goya\'s "Los Desastres de la Guerra" (5 September 2026']),  # Goya's Disasters prints plus living artists' projects
    'frederik-meijer-gardens-sculpture-park': (['modern', 'contemporary'], ['works by artists such as Georges Minne and Joel Shapiro']),  # Sculpture by Minne (modern) and Shapiro (contemporary).
    'fresh-milk-art-platform-st-george': (['contemporary'], ['Artist-led platform for Caribbean visual artists, with its studio', 'Runs a micro-residency (usually one month, 2013 to 2019']),  # Artist-led platform running residencies for Caribbean artists.
    'fundacion-ludwig-de-cuba': (['contemporary'], ['supports artists, art projects and exhibitions and sponsors exchange programmes']),  # Supports working artists and exchange programmes.
    'fundación-sala-mendoza-caracas': (['contemporary'], ['It also runs the Premio Mendoza, which selects 20 artists each year']),  # Annual prize selecting current artists.
    'fundação-bienal-de-são-paulo-são-paulo': (['contemporary'], ['The 36th Bienal, curated by Bonaventure Soh Bejeng Ndikung']),  # biennial of current art, 125 participants
    'g-a-s-foundation-guest-artists-space': (['contemporary'], ['Programmes: residencies and fellowships, public events']),  # Residency programme founded by Yinka Shonibare
    'galeri-nasional-indonesia': (['c19', 'modern'], ['among them Raden Saleh, Affandi and Basuki Abdullah', 'Wassily Kandinsky, Sonia Delaunay and Zao Wou Ki']),  # Raden Saleh (19th c.) and modernists like Kandinsky.
    'galeria-de-la-raza-san-francisco': (['contemporary'], ['exhibitions and performance, an artist fellowship, the ReGen Artist Fund']),  # Artist fellowship and fund for current artists.
    'gallen-kallela-museum': (['c19', 'modern'], ['Named for the painter Akseli Gallen-Kallela (1865 to 1931)']),  # studio museum of painter working 1880s to 1931
    'gallerie-nazionali-di-arte-antica-palazzo-barberini-and-galleria-corsini': (['old'], ['works by Gian Lorenzo Bernini, Caravaggio and Valentin de Boulogne']),  # Baroque masters Bernini and Caravaggio.
    'gapar-aitiev-kyrgyz-national-museum-of-fine-arts-bishkek': (['old', 'c19', 'modern'], ['is the core, beside Russian painting of the 18th to 20th centuries']),  # Russian painting of the 18th to 20th centuries.
    'gaza-biennale-gaza': (['contemporary'], ['among them Alfredo Jaar, Walid Raad and Shirin Neshat']),  # biennial of living Palestinian and international artists
    'geelong-gallery-geelong': (['c19'], ['Eugene von Guerard\'s "View of Geelong" (1856)', 'Frederick McCubbin\'s "A bush burial" (1890)']),  # Named works dated 1856 and 1890
    'georgia-okeeffe-museum-santa-fe': (['modern'], ["The collection holds 140 O'Keeffe oil paintings"]),  # Paintings by modernist Georgia O’Keeffe.
    'ghetto-biennale-port-au-prince': (['contemporary'], ["hosted by the artists' collective Atis Rezistans, every two years since December 2009"]),  # Biennale of current work by living artists
    'gilcrease-museum': (['c19'], ['about 2,000 works from the Thomas Moran estate in 1948']),  # Thomas Moran estate works, nineteenth-century painter.
    'grazer-kunstverein': (['contemporary'], ['screenings and discussions with Austrian and international artists', 'In autumn 2026 it shows Martin Maloney']),  # Shows current artists such as Martin Maloney.
    'great-northern-arts-festival-inuvik': (['contemporary'], ['100 artists from across northern Canada came for the 25th anniversary']),  # annual festival of living northern artists
    'green-papaya-art-projects-manila': (['contemporary'], ['Programme: exhibitions, residencies, talks and archival work']),  # Artist-run space running exhibitions and artist residencies
    'groeningemuseum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['six centuries of Belgian visual art on show', 'from Flemish primitives such as Jan van Eyck, Hans Memling']),  # Six centuries, Van Eyck to Raoul De Keyser.
    'groninger-museum-groningen': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['archaeology, Groningen history, applied arts, old and contemporary art, De Ploeg']),  # Archaeology, old art, De Ploeg and contemporary art.
    'gropius-bau': (['ancient', 'contemporary'], ['ancient Egyptian treasures (2006, about 450,000 visitors) and Yayoi Kusama (2021)', 'Exhibitions have included Christo and Jeanne-Claude (2001)']),  # ancient Egypt show and Christo, Kusama exhibitions
    'grunt-gallery-vancouver': (['contemporary'], ['Its activities have grown to residencies, public art, international exchanges']),  # Artist-run centre with residencies and performance biennial
    'gudskul-ruangrupa-jakarta': (['contemporary'], ['Collective learning space for art at Jl.', 'topics include archival, film, video and new media art']),  # Collective space teaching new media and current art.
    'hakone-open-air-museum-hakone': (['modern'], ['names Picasso, Henry Moore and Taro Okamoto among the artists']),  # Picasso, Henry Moore and Taro Okamoto named
    'hammer-museum': (['c19', 'modern'], ['The collection includes about 7,500 Daumier works', 'It opened on 28 November 1990 with a Kazimir Malevich exhibition']),  # Daumier holdings and a Malevich exhibition.
    'hampton-university-museum': (['modern'], ['Jacob Lawrence, Romare Bearden and John Biggers are central']),  # Lawrence, Bearden and Biggers are twentieth-century artists.
    'hangar-barcelona': (['contemporary'], ["3Cat reports 19 artists' studios and an artist residence"]),  # production centre with studios and residence
    'hangar-lisboa': (['contemporary'], ['Artist-run centre for artistic research, exhibitions, residencies and studios']),  # Artist-run centre with residencies and studios
    'heard-museum-phoenix': (['ancient', 'contemporary'], ['Much of its archaeological material came from the La Ciudad ruin', 'the Heard Museum Guild Indian Fair and Market, held each March']),  # archaeological material and living Native artists' market
    'heidi-horten-collection': (['c19', 'modern', 'contemporary'], ['1990s purchases of Renoir, Miró, Matisse, Klee, Magritte', 'Pop art by Warhol and Lichtenstein, and Hirst, Polke and Richter']),  # Renoir, Matisse and Klee through Warhol and Hirst
    'hiap-helsinki': (['contemporary'], ['International artist residency and exhibition programme with its office']),  # Artist residency and exhibition programme.
    'hong-kong-museum-of-art': (['ancient', 'modern'], ['Chinese antiquities, modern and Hong Kong art', 'over 450 items from Wu Guanzhong and his family']),  # Chinese antiquities plus modern art, Wu Guanzhong.
    'hudson-river-museum': (['c19', 'modern'], ['Hudson River School artists such as Jasper F.', 'works by Red Grooms, Hiram Powers and Sylvia Sleigh']),  # Hudson River School and twentieth-century artists.
    'human-resources-la': (['contemporary'], ['who wanted to put performance art ahead of static displays']),  # performance art space founded 2010
    'ilulissat-art-museum': (['modern'], ['colonial-era paintings by Emanuel A.']),  # Paintings by Petersen and Moltke, early twentieth century
    'image-factory-art-foundation-imagination-factory-belize-city': (['contemporary'], ['hosts exhibitions by local and regional artists', 'and international ones, as well as workshops, classes and residencies']),  # Exhibitions and residencies for living artists.
    'instituto-de-artivismo-hannah-arendt-instar': (['contemporary'], ['in the home of its founder, the artist Tania Bruguera', 'at the address, during the 12th Havana Biennial']),  # artivism institute of living artist Bruguera
    'instituto-tunga-rio-de-janeiro': (['contemporary'], ['disseminate" the work of the Brazilian artist Tunga']),  # Devoted to Tunga, born 1952.
    'johannesburg-art-gallery-johannesburg': (['modern'], ["to buy a work by a Black artist, Gerard Sekoto's"]),  # Holds a Gerard Sekoto, bought 1940.
    'juming-museum-new-taipei': (['modern', 'contemporary'], ['Founded by the sculptor Ju Ming (born 1938, died 2023)']),  # Sculpture park of Ju Ming, working 1960s to 2010s
    'k-nstlerhaus-bethanien-berlin': (['contemporary'], ['International Studio Programme brings around 40 artists a year']),  # International residency programme for current artists.
    'karachi-biennale-trust-karachi': (['contemporary'], ['Adeela Suleman\'s "Killing Fields of Karachi", 444 tombstones']),  # Biennale showing living artists such as Adeela Suleman
    'ker-thiossane-dakar': (['contemporary'], ['Programmes: multimedia workshops and production residencies, the Afropixel festival']),  # Multimedia residencies and Biennale de Dakar work.
    'kin-artstudio-kinshasa': (['contemporary'], ['began in 2010 as a project to support younger emerging artists']),  # studio and residency for emerging artists
    'kingston-creative': (['contemporary'], ['Its first project was painting murals on Water Lane.']),  # Murals painted since 2017 in the art district
    'kling-og-bang-reykjavik': (['contemporary'], ['no platform for young or emerging artists to exhibit', 'Ragnar Kjartansson\'s "The Visitors" was presented with Kling & Bang in 2013']),  # Artist-run gallery for emerging artists, Kjartansson.
    'konsthall-c-stockholm': (['contemporary'], ['an artist-run project space into "an established contemporary art platform"', "an artist-in-residence platform, a citizens' archive"]),  # Calls itself a contemporary art platform.
    'korean-art-gallery-pyongyang': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['from reproductions of Koguryo tomb paintings through Korean history to socialist realist works']),  # Tour runs from Koguryo tomb paintings to socialist realism
    'kr-ller-m-ller-museum': (['c19', 'modern'], ['the second-largest group of Van Gogh paintings', 'works by Picasso, Mondrian, Seurat and Braque']),  # Van Gogh, Seurat and modernists Picasso, Mondrian.
    'kuindzhi-art-museum': (['c19'], ['Museum of the painter Arkhip Kuindzhi in Mariupol, a couple of blocks']),  # Devoted to nineteenth-century painter Arkhip Kuindzhi.
    'kunstfort-bij-vijfhuizen': (['contemporary'], ['presentation spaces, studio homes for artists']),  # Art centre with artist studio homes, group exhibitions
    'kunstforum-wien-bank-austria': (['c19', 'contemporary'], ["'Gauguin Unexpected' ran until 19 January 2025", "'Anton Corbijn: Favourite Darkness' was planned from 15 February"]),  # Gauguin show and Anton Corbijn (born 1955) show.
    'kunsthalle-recklinghausen-recklinghausen': (['modern', 'contemporary'], ['includes Emil Schumacher, Karl Otto Götz, Gerhard Richter and Timm Ulrichs', 'the biennial "junger westen" art prize']),  # Schumacher, Götz, Richter, Ulrichs and a biennial prize
    'kunstinstituut-melly': (['contemporary'], ['Founded in 1990 as the Witte de With Center for Contemporary Art', 'after Ken Lum\'s artwork "Melly Shum Hates Her Job" (1989)']),  # Former Center for Contemporary Art; Ken Lum 1989.
    'kunstmuseum-den-haag': (['modern'], ['home to the largest Mondriaan collection in the world', "Wikipedia says, Mondrian's last work, Victory Boogie-Woogie"]),  # largest Mondrian collection, Victory Boogie-Woogie
    'kunstnernes-hus-oslo': (['contemporary'], ["Its own site calls it Norway's oldest artist-run institution", 'The Autumn Exhibition, a juried show, runs every year.']),  # Artist-run house with annual juried exhibition
    'kunstverein-für-die-rheinlande-und-westfalen-düsseldorf': (['contemporary'], ['offered studio and travel grants to Kunstakademie students']),  # Kunstverein supporting art students and current shows.
    'kyoto-city-kyocera-museum-of-art-kyoto': (['contemporary'], ['added Higashiyama Cube, a new building for contemporary art']),  # Has a building for contemporary art.
    'laboral-centro-de-arte-y-creaci-n-industrial-gij-n': (['contemporary'], ['On site: exhibitions and artistic residencies, plus an educational programme']),  # art centre with artistic residencies
    'lalit-kala-akademi': (['modern', 'contemporary'], ['among them works by M.F.', 'the annual National Exhibition of Art, the Triennale-India']),  # Indian modernists plus national exhibitions and triennale.
    'laongo-granite-sculpture-symposium': (['contemporary'], ['Named for the village of Laongo, where invited sculptors carve granite on site']),  # Symposium where invited sculptors carve new work.
    'le-18-marrakech': (['contemporary'], ['Independent art space and artist residency in the medina of Marrakech', 'Took part in documenta fifteen in 2022']),  # artist residency, documenta fifteen participant
    'le-cube-independent-art-room-rabat': (['contemporary'], ['the "summers lab" for young Moroccan artists', 'held 111 exhibitions, 138 events and 70 artist residencies']),  # Residencies and labs for young artists.
    'lenbachhaus': (['modern', 'contemporary'], ["the world's largest collection of Blue Rider (Der Blaue Reiter) art", 'and contemporary art collected since the 1980s']),  # Blue Rider collection plus contemporary art.
    'liljevalchs-konsthall': (['contemporary'], ['each year opens with the juried Vårsalongen', 'the first independent public art hall for contemporary art in Sweden']),  # annual juried salon of current art
    'longhouse-reserve': (['modern', 'contemporary'], ['permanent works by Yoan Capote, Buckminster Fuller, Yoko Ono and Willem de Kooning']),  # De Kooning, Ono and Capote (born 1977).
    'lviv-national-art-gallery': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['It has over 60,000 pieces that span seven centuries']),  # collection of 60,000 pieces spans seven centuries
    'mansudae-art-studio-pyongyang': (['contemporary'], ['roughly 1,000 of them artists, in 13 production groups']),  # State studio where working artists produce current art
    'mare-muzeul-de-arta-recenta': (['modern', 'contemporary'], ['Ion Țuculescu, Andrei Cădere, Horia Bernea', 'Dan Perjovschi, Hermann Nitsch, Lucio Fontana, Olafur Eliasson']),  # Țuculescu and Fontana to Perjovschi and Eliasson
    'meadows-museum': (['old', 'modern', 'contemporary'], ['with works by Velazquez (Portrait of King Philip IV', 'Goya (Yard with Madmen), El Greco, Ribera, Picasso and Dali', 'and outdoor works by Jaume Plensa and Santiago Calatrava']),  # Velazquez, Goya to Picasso, Dali and Plensa.
    'mediamatic-amsterdam': (['contemporary'], ['4 new exhibitions and installations, 120 workshop sessions', '37 tours, 7 residencies and 58 publications']),  # New exhibitions, installations and residencies.
    'minneapolis-institute-of-art': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['about 100,000 objects from six continents and about 5,000 years']),  # Objects spanning about 5,000 years, Roman marble included
    'misk-art-institute': (['contemporary'], ['the Masaha residencies, education programmes, an annual grant', 'over 40 works by more than 30 Saudi and resident artists']),  # Residencies and shows of current Saudi artists.
    'montresso-art-foundation-jardin-rouge-marrakech': (['contemporary'], ['Artist residency and art space among olive groves', 'about thirty artists a year, many with a street-art background']),  # residency for current street and visual artists
    'mosaic-rooms-london': (['contemporary'], ['a permanent stained-glass commission by Dima Srouji, "Four Moons from Home" (2026)', 'Reopened on 18 February 2026 with a solo show by Bouchra Khalili']),  # Dima Srouji commission and Bouchra Khalili solo show
    'munch-oslo': (['c19', 'modern'], ['Museum dedicated to Edvard Munch, in the Bjorvika waterfront district']),  # Munch worked 1880s to 1944
    'munson-williams-proctor-arts-institute': (['c19'], ["Thomas Cole's four-part The Voyage of Life painted in 1839 and 1840", 'Hudson River School landscapes by Frederic Church']),  # Hudson River School and Cole's 1839-40 series
    'mus-e-national-des-beaux-arts-d-alger-algiers': (['c19', 'modern'], ['from Delacroix, Monet and Matisse to Baya, Yellès and Racim']),  # Delacroix and Monet to Matisse and Baya.
    'musee-guimet': (['old'], ['Edo-period Japanese illustrated books, Chinese and Korean sutras']),  # Edo-period books; other holdings undated
    'museo-de-antioquia-medellín': (['modern', 'contemporary'], ['Plaza Botero opened in 2002 with 23 monumental sculptures']),  # Botero sculptures and works donated from 1978
    'museo-de-arte-colonial': (['old', 'c19'], ['Museum of colonial furniture and decorative art']),  # Colonial-era Cuban decorative art, about 1500 to 1898.
    'museo-de-arte-costarricense-mac-san-jos': (['modern', 'contemporary'], ['Amighetti\'s 1948 mural "Agriculture" is on display', 'Francisco Amighetti, Federico Herrero and Luis Chacón']),  # 1948 Amighetti mural and living artist Federico Herrero.
    'museo-de-arte-de-el-salvador-marte-san-salvador': (['modern'], ["sketches and plans for Francisco Zúñiga's 1956 Monumento a la Constitución"]),  # sketches for Zúñiga's 1956 monument
    'museo-de-arte-de-puerto-rico': (['old', 'modern'], ['José Campeche\'s "Virgen de la Soledad de la Victoria" (1782 to 1789)', '"Armando Reverón: El Caribe y la ausencia renovada"']),  # Campeche 1780s work and Reverón exhibition
    'museo-de-los-pintores-oaxaqueños-oaxaca': (['modern', 'contemporary'], ["its 2026 Pedro Friedeberg show combined works from MUPO's own holdings"]),  # Holds works by living artist Pedro Friedeberg.
    'museo-experimental-el-eco-mexico-city': (['modern', 'contemporary'], ['showed works by Henry Moore and Carlos Mérida', 'new commissions by Leo Marz and Alberto Odériz']),  # Moore and Mérida, Goeritz drawings, new commissions
    'museo-nacional-de-arte': (['c19', 'modern'], ['with 1,505 graphic works, chiefly 19th-century lithographs', 'with portraits of her by Siqueiros, Soriano, Rivera']),  # 19th-century graphics and Rivera, Siqueiros portraits.
    'museo-nacional-de-artes-visuales': (['c19', 'modern'], ['mostly by Uruguayan artists among them Torres García, Figari and Blanes']),  # Blanes nineteenth century; Torres García and Figari modern.
    'museo-napoleonico-de-la-habana': (['c19'], ['Museum of Napoleonic art and memorabilia']),  # Napoleonic art and memorabilia, early nineteenth century
    'museo-nazionale-etrusco-di-villa-giulia': (['ancient'], ['to promote its collections and Etruscan culture', 'the Sarcofago degli sposi, the Apollo di Veio']),  # Etruscan antiquities such as Apollo di Veio.
    'museu-de-arte-moderna-do-rio-de-janeiro-rio-de-janeiro': (['modern'], ['of the collection, among them works by Picasso, Miró and Dalí']),  # Collection included Picasso, Miro, Dali before 1978 fire.
    'museu-lasar-segall-são-paulo': (['modern'], ['Wikipedia counts more than 3,000 works by Segall in the collection']),  # works by Segall, active 1910s to 1957
    'museu-nacional-de-belas-artes': (['c19'], ['The Galeria do Século XIX, about 650 m²', "holds Victor Meirelles's 'A Primeira Missa no Brasil' and Pedro Américo's"]),  # Nineteenth-century gallery with Meirelles and Pedro Americo.
    'museu-oscar-niemeyer-mon': (['modern'], ['Tarsila do Amaral, Cândido Portinari, Oscar Niemeyer, Andy Warhol']),  # Tarsila, Portinari, Warhol: twentieth-century artists.
    'museum-arnhem-arnhem': (['modern'], ['reopened as a museum of modern art in 1954']),  # reopened as a museum of modern art
    'museum-of-fine-arts-boston': (['ancient', 'old', 'contemporary'], ['Ancient Egypt, Nubia and the Near East;', 'Contemporary Art;', 'and Textile and Fashion Arts, with a Center for Netherlandish Art']),  # Ancient, Netherlandish and contemporary departments named.
    'museum-of-norilsk': (['contemporary'], ['She also founded the PolArt polar art residency and curates it']),  # PolArt residency hosts current artists
    'museum-tinguely': (['modern', 'contemporary'], ["a permanent display of four decades of Tinguely's work"]),  # Tinguely's work, 1950s to 1991
    'mystetskyi-arsenal': (['contemporary'], ['the GOGOLfest festival and the ARSENALE 2012 biennial']),  # hosted a contemporary art biennial
    'nasher-sculpture-center': (['contemporary'], ["and James Turrell's skyspace Tending (Blue)"]),  # Turrell skyspace, a contemporary installation.
    'nasjonalmuseet-national-museum-of-norway': (['c19', 'contemporary'], ['among them the first version of Edvard Munch\'s "The Scream"', 'a merger of the National Gallery, the Museum of Contemporary Art']),  # Munch's Scream; merged Museum of Contemporary Art.
    'national-art-gallery-of-namibia-windhoek': (['contemporary'], ['European art and exhibitions by local artists', 'The 2025/2026 Bank Windhoek Triennial opened on 18 August 2026']),  # local artists' shows and current triennial
    'national-art-gallery-of-the-bahamas-nassau': (['contemporary'], ['Programmes include a biennial National Exhibition']),  # Biennial National Exhibition of current Bahamian art
    'national-art-museum-belarus-minsk': (['modern'], ['came partly from the Vitebsk Museum of Modern Art (1919 to 1925)', 'reports that Marc Chagall\'s "Stroll" ("Progulka"), one panel of a triptych']),  # Vitebsk modern art holdings and Chagall.
    'national-art-museum-of-china': (['modern'], ['It includes classical Chinese masters and foreign artists such as Picasso and Dalí']),  # Holds works by foreign artists Picasso and Dalí.
    'national-galleries-of-scotland': (['modern'], ['and the Scottish National Gallery of Modern Art in Edinburgh']),  # Runs the Scottish National Gallery of Modern Art.
    'national-gallery-of-arts-tirana': (['modern'], ['with a permanent collection focused on Socialist Realism']),  # permanent collection of Albanian Socialist Realism
    'national-gallery-of-ireland': (['old', 'c19', 'modern'], ['with Claude, Poussin, Titian, Van Dyck, Gainsborough and Reynolds', '93 Barbizon School works from Alfred Chester Beatty', 'bequest of 1987 with Picasso and Jack B.']),  # Old masters, Barbizon School, Picasso and Yeats.
    'national-gallery-of-jamaica-kingston': (['modern', 'contemporary'], ['Programmes include the Jamaica Biennial, the Young Talent series', "The Edna Manley Galleries, dedicated to Manley's life and work"]),  # Jamaica Biennial plus Edna Manley galleries.
    'national-gallery-of-victoria': (['c19', 'contemporary'], ["acquisitions such as Hokusai's The great wave off Kanagawa", '191 fashion works by Comme des Garçons and Issey Miyake designers']),  # Hokusai print and current fashion, Kusama show
    'national-museum-in-krakow': (['old', 'c19'], ["Henryk Siemiradzki's gift of the painting", 'The Czartoryski Museum branch shows Leonardo da Vinci\'s "Lady with an Ermine"']),  # Leonardo and Siemiradzki’s 1876 painting.
    'national-museum-of-serbia': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['spans 5,000 m² over three levels from the Palaeolithic to the 20th century']),  # Permanent display runs Palaeolithic to twentieth century
    'national-portrait-gallery-smithsonian': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['a portrait of every US president centred on the Lansdowne portrait']),  # presidential portraits from 1796 Lansdowne to today
    'national-taiwan-museum-of-fine-arts-taichung': (['contemporary'], ['it runs the Asian Art Biennial (from 2007), the Taiwan Biennial (from 2008)']),  # Runs Asian Art and Taiwan biennials of current art
    'nesr-art-foundation': (['contemporary'], ['runs an artist residency, a collection with an active loan programme']),  # Artist residency for current artists.
    'neues-museum': (['ancient'], ['the bust of Queen Nefertiti, about 1340 BC, and the Berlin Gold Hat']),  # Egyptian and prehistoric collections, Nefertiti
    'neues-museum-nurnberg': (['contemporary'], ['a Günther Förg show and a Gerhard Richter show']),  # Current shows of Förg and Richter
    'new-britain-museum-of-american-art': (['modern'], ['Low Illustration Collection with works by Norman Rockwell']),  # Holds Norman Rockwell illustration works.
    'new-york-academy-of-art-new-york': (['contemporary'], ['a two-year MFA, a one-year certificate, a summer residency']),  # Graduate art school with a residency
    'nezu-museum-tokyo': (['old'], ['Museum of pre-modern Japanese and East Asian art', 'Nezu Kaichiro bought Ogata Korin\'s "Irises" screen in 1914']),  # Pre-modern Japanese art, Ogata Korin screen.
    'nhaka-gallery-formerly-gallery-delta': (['contemporary'], ["dynamic space for nurturing Zimbabwe's next generation of artists", 'Berry Bickle, Portia Zvavahera and Richard Mudariki']),  # Shows emerging Zimbabwean artists born after 1945.
    'noguchi-museum': (['modern', 'contemporary'], ["Museum and sculpture garden of Isamu Noguchi's work in Long Island City"]),  # Noguchi worked 1920s to 1988
    'nsf-antarctic-artists-and-writers-program': (['contemporary'], ['the artists Todd Anderson and Ian van Coller (2019)']),  # Programme sends living artists to make new work
    'nuuk-art-museum-nuuk-kunstmuseum-nuuk': (['c19', 'modern', 'contemporary'], ['Rasmussen, Harald Moltke and Emanuel A.', 'Hans Lynge, Anne-Birthe Hove and Pia Arke', 'project of 2004 by Inuk Silis Høegh']),  # Rasmussen, Petersen to Pia Arke and 2004 project.
    'o-overgaden-copenhagen': (['contemporary'], ['about eight large exhibitions a year by emerging Danish and international artists']),  # large exhibitions by emerging Danish and international artists
    'oceania-centre-for-arts-culture-and-pacific-studies-usp-suva': (['contemporary'], ['Hosts the Oceania Pacific Arts Residency', 'develop new forms and styles, rooted in Pacific identity']),  # Arts residency and new Pacific forms.
    'official-unofficial-belarus-belarus-at-the-venice-biennale-2026-collateral-event-venice': (['contemporary'], ['Artists: Sergey Grinevich (site-specific paintings in the church)']),  # 2026 Biennale event of living artists
    'ohara-museum-of-art-kurashiki': (['old', 'c19', 'modern'], ['among them pieces by El Greco, Gauguin, Monet and Matisse']),  # El Greco, Monet, Gauguin and Matisse.
    'ot301-amsterdam': (['contemporary'], ["a non-profit print shop and about fifteen artists' workspaces"]),  # Venue with working artists' studios and gallery
    'paekho-art-studio': (['contemporary'], ['now a cooperative of more than 250 painters, sculptors and graphic artists']),  # Working cooperative of current painters and sculptors.
    'palacio-de-bellas-artes': (['modern'], ['It has murals by Diego Rivera, David Alfaro Siqueiros, José Clemente Orozco']),  # Mexican muralists Rivera, Siqueiros, Orozco
    'palazzo-grassi-and-punta-della-dogana': (['contemporary'], ['Third Person" at Punta della Dogana (29 March', 'The Promise of Change" at Palazzo Grassi']),  # Shows of living artists Simpson and Armitage.
    'pallas-projects-dublin': (['contemporary'], ['Not-for-profit artist-run gallery and studios at 115-116 The Coombe', 'annual Artist-Initiated Projects chosen by open call']),  # Artist-run gallery and studios with open calls.
    'pera-museum-istanbul': (['c19'], ['Orientalist painting, Osman Hamdi Bey among the painters']),  # Orientalist painting including Osman Hamdi Bey
    'philadelphia-museum-of-art': (['c19', 'modern'], ["purchases such as Cézanne's The Bathers ($110,000 in 1937)", 'the Walter and Louise Arensberg collection with its Marcel Duchamp works']),  # Cézanne, Eakins, Tanner and Duchamp holdings
    'picha-lubumbashi-biennale-lubumbashi': (['contemporary'], ['an annual program of residencies, workshops and exhibitions', 'among them Sammy Baloji and Jean Katambayi Mukendi']),  # Biennale and residencies by living Congolese artists.
    'pikene-pa-broen-kirkenes': (['contemporary'], ['first held in 2004, the residency programme BAR International']),  # Runs a residency and works with living artists.
    'pinacoteca-ambrosiana': (['old'], ["Leonardo da Vinci's Portrait of a Musician, Caravaggio's Basket of Fruit"]),  # Leonardo, Caravaggio, Raphael, Titian highlights
    'pinacoteca-di-brera': (['old', 'c19', 'modern'], ["Raphael's Marriage of the Virgin and Caravaggio's Supper at Emmaus", 'Boccioni, Modigliani, Morandi, Carrà, Picasso and Braque', "Picasso and Braque, plus Pellizza da Volpedo's Fiumana"]),  # Raphael, Caravaggio, Pellizza and Boccioni to Picasso.
    'portland-museum-of-art-portland-maine': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['artworks from the 18th century to the present, among them Homer, Monet and Picasso']),  # 18th century to the present
    'potter-museum-of-art-melbourne': (['modern', 'contemporary'], ['material from the Grainger Museum and the Norman Lindsay collection', 'seven new commissions by First Nations artists']),  # Norman Lindsay collection and new First Nations commissions
    'pro-arte-foundation-st-petersburg': (['contemporary'], ['Its festivals are "Contemporary Art in a Traditional Museum"', 'It won the state "Innovation" prize in contemporary art in 2021']),  # contemporary art festivals and prize
    'proyecto-martadero-cochabamba': (['contemporary'], ['II Concurso Nacional Bienal de Arte Contemporáneo (CONART)', 'plus an open-air stage, a sound studio, a six-place residency flat']),  # Hosted contemporary art biennial; runs residencies
    'qagoma-brisbane': (['contemporary'], ['QAGOMA hosts the Asia Pacific Triennial of Contemporary Art']),  # hosts the Asia Pacific Triennial of Contemporary Art
    'qatar-museums-doha': (['modern'], ['Mathaf: Arab Museum of Modern Art']),  # Runs Mathaf, the Arab Museum of Modern Art
    'quadriennale-di-roma': (['modern', 'contemporary'], ['The first edition, directed by general secretary Cipriano Efisio Oppo', 'ran at Palazzo Esposizioni Roma from October 2025 to January 2026']),  # National art shows from 1931 to 2025 edition.
    'rak-art-foundation-ras-al-khaimah': (['modern', 'contemporary'], ['among them Pierre Soulages, Damien Hirst, Fernando Botero, Mohammed Melehi']),  # Soulages, Botero, Melehi and Hirst
    'recess-brooklyn-new-york': (['contemporary'], ['Session, its artist residency programme, began with its first artist in 2009']),  # Artist residency programme and Gaza Biennale pavilion
    'rijksakademie-amsterdam': (['contemporary'], ['About 23 artists are selected each year', 'Postgraduate art academy and residency at Sarphatistraat 470, Amsterdam']),  # Residency for about 23 artists a year.
    'riwaq-biennale-ramallah': (['contemporary'], ['curated by Reem Fadda and Charles Esche as tours, curated conversations and temporary interventions']),  # Biennale of temporary interventions by current artists
    'royal-academy-of-arts-london': (['contemporary'], ['The annual Summer Exhibition shows public submissions and works by Royal Academicians']),  # Summer Exhibition of current submissions and Academicians.
    'rubin-museum-of-art': (['old'], ['It has nearly 4,000 Himalayan art pieces that span 1,500 years']),  # Himalayan art spanning 1,500 years.
    'russian-pavilion-at-the-venice-biennale-venice': (['contemporary'], ['"The Tree Is Rooted in the Sky", sound performances by 38 artists']),  # 2026 Biennale pavilion of sound performances
    'ruya-foundation-baghdad': (['contemporary'], ["commissions Iraq's national pavilion at the Venice Biennale", '2017 ("Archaic") and 2019 (Serwan Baran\'s "Fatherland")']),  # Venice pavilions of current Iraqi artists.
    'sa-sa-art-projects-phnom-penh': (['contemporary'], ['residencies for young Cambodian artists, and exhibitions', 'that embraced diverse and experimental art practices']),  # Artist-run space with residencies for young artists.
    'saint-louis-art-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['The museum says its collection covers virtually every culture and period']),  # collection covers virtually every period
    'samstag-museum-of-art-adelaide': (['contemporary'], ["South Australia's largest contemporary art gallery"]),  # Describes itself as a contemporary art gallery
    'sapporo-international-art-festival-sapporo': (['contemporary'], ['exhibits artworks and new forms of expression from around the world']),  # triennial of new work and media art
    'sarestoniemi-museum-kittila': (['modern'], ['Home and art museum of the painter Reidar Särestöniemi (1925 to 1981)']),  # Särestöniemi's work, about 1950 to 1981
    'sarjeant-gallery-whanganui': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['span about four centuries of European and New Zealand art']),  # Four centuries of European and New Zealand art.
    'schaulager': (['contemporary'], ['with an exhibition dedicated to the Albanian artist Anri Sala', 'an extension for large installations and multimedia works rarely lent']),  # Anri Sala show and multimedia installations.
    'schinkel-pavillon': (['modern', 'contemporary'], ['a platform for experimental contemporary sculpture, installation and media art', 'Autumn 2026: a Helmar Lerski solo show']),  # contemporary programme plus Lerski photography show
    'selasar-sunaryo-art-space-bandung': (['modern', 'contemporary'], ['with Agus Suwage, Melati Suryodarmo, Rita Widagdo and Le Corbusier', 'Hundreds of exhibitions and workshops, as well as residencies, since 1998']),  # Living Indonesian artists, residencies and Le Corbusier.
    'seoul-museum-of-art-seoul': (['contemporary'], ['Nanji Residency (2006), Buk-Seoul Museum of Art (2013)', 'Photo SeMA (2025) and the SeMA Nam June Paik Memorial House']),  # Nanji artist residency and Nam June Paik house
    'serlachius-museums-mänttä': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ["It centres on Finland's Golden Age art, with old European art", 'early modernist works and a body of contemporary art']),  # Old European art through Golden Age to contemporary.
    'sharjah-museum-of-islamic-civilization': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['more than 5,000 objects across 1,400 years in seven galleries']),  # Objects across 1,400 years to the present.
    'shepparton-art-museum-shepparton': (['contemporary'], ['It hosts the Sidney Myer Fund Australian Ceramic Award']),  # hosts current ceramic and Indigenous art awards
    'sinuiju-art-gallery': (['contemporary'], ['mostly by local artists, and tourist trinkets.']),  # Sells current work by local artists
    'skulpturenpark-waldfrieden': (['modern', 'contemporary'], ['works by Cragg, Joseph Beuys, Joan Miró, Thomas Schütte, Henry Moore']),  # Miro, Moore, Beuys and Cragg, Schutte.
    'smack-mellon-brooklyn': (['contemporary'], ['"nurture and support emerging, under-recognized mid-career, and women artists"']),  # Supports emerging and mid-career artists.
    'soma-mexico-city': (['contemporary'], ['which included Francis Alÿs, Teresa Margolles, Mario García Torres']),  # artist-run school and residency, living artists
    'sompo-museum-of-art': (['c19', 'modern'], ["It has Van Gogh's Sunflowers, in the collection since 1987", '240 works and related materials by the oil painter Seiji Togo']),  # Van Gogh's Sunflowers and works by Seiji Togo
    'songeun-seoul': (['contemporary'], ['the SongEun Art Award, for artists aged 45 and under']),  # Award and shows for artists under 45.
    'stadel-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], ['with a collection the museum says spans 700 years of art']),  # collection spans 700 years of art
    'storefront-art-architecture-new-york': (['contemporary'], ['a new facade mural by Guadalupe Rosales with Lokey Calderon']),  # New mural commission by living artist Guadalupe Rosales
    'studio-voltaire': (['contemporary'], ['It champions emerging and under-represented artists']),  # Champions emerging artists, studios and residency.
    'sun-mu-studio-dmz': (['contemporary'], ['The work base and website of the pseudonymous North Korean defector artist']),  # Studio of a living defector artist.
    'talbot-rice-gallery-edinburgh': (['contemporary'], ['among them a contemporary white cube', 'Solo shows give international artists access to university research']),  # Contemporary white cube for current international artists.
    'taller-experimental-de-grafica-de-la-habana': (['contemporary'], ['A committee chooses new member artists only every four or five years', 'with works by 67 Cuban artists, opened on 24 November 2022']),  # Working print studio with current member artists.
    'tallinna-kunstihoone-tallinn': (['contemporary'], ['Contemporary art hall on Freedom Square (Vabaduse väljak), Tallinn']),  # describes itself as a contemporary art hall
    'tank-shanghai': (['contemporary'], ['a teamLab installation, a solo show by Adrián Villar Rojas']),  # Shows by teamLab and Villar Rojas (born 1980).
    'tarrawarra-museum-of-art': (['contemporary'], ['the TarraWarra Biennial, founded by Maudie Palmer in 2006', 'sculptures in the grounds, among them Callum Morton\'s "Valhalla"']),  # Biennial and Callum Morton sculpture.
    'tashkeel-dubai': (['contemporary'], ['Studio and gallery organisation, with residencies, for visual artists']),  # studios and residencies for current artists
    'tate-st-ives': (['modern'], ['among them Barbara Hepworth, Marlow Moss, Naum Gabo and Patrick Heron']),  # Hepworth, Moss, Gabo and Heron, St Ives modernists
    'tavros-athens': (['contemporary'], ['It opened in October 2019 with Jonas Dahlberg']),  # Opened with Jonas Dahlberg, born 1970.
    'teshima-art-museum': (['contemporary'], ["Rei Naito's permanent installation Matrix, housed in the museum, to 2010"]),  # Single installation by Rei Naito, 2010
    'the-bowes-museum': (['old', 'c19'], ['paintings by El Greco, Goya and Canaletto are in the collection']),  # El Greco, Canaletto and Goya paintings.
    'the-frick-collection': (['old', 'c19'], ['paintings by Cimabue, Duccio, Piero della Francesca, Giovanni Bellini, Titian, Vermeer', 'Whistler and Watteau (The Portal of Valenciennes']),  # Cimabue to Vermeer, Watteau and Whistler.
    'the-hepworth-wakefield': (['modern', 'contemporary'], ['44 plaster and aluminium working models donated by the Hepworth family', 'launched the biennial 30,000 pound Hepworth Prize for Sculpture in 2015']),  # Hepworth models plus a current sculpture prize.
    'the-muse-multi-studios': (['contemporary'], ['Its work is exhibitions, residencies, publications, curation and consultation', 'worked with almost 40 artists on solo or group shows']),  # Residencies and shows of current Sudanese artists.
    'the-newbridge-project-newcastle': (['contemporary'], ['"an artist-led space that supports artists, curators and communities."', 'offered affordable studios to early-career artists']),  # Artist-led studios for early-career artists.
    'the-polygon-gallery-north-vancouver': (['contemporary'], ['It had 12 exhibitions with 90 artists in 2024', 'a 10-year public art commissioning programme']),  # current exhibitions and public art commissions
    'the-royal-standard-liverpool': (['contemporary'], ["home to Liverpool's largest community of artists", 'Programme: studios, public events, residencies, exhibitions and gallery hire']),  # Artist-led studios, residencies and exhibitions.
    'the-studio-museum-in-harlem': (['c19', 'modern', 'contemporary'], ['nearly 9,000 works by more than 800 artists across 200 years', 'among them works by David Hammons, Betye Saar and Romare Bearden', 'Each year it gives three artists an eleven-month residency']),  # Works across 200 years plus artist residencies.
    'thecube-project-space-taipei': (['contemporary'], ['Mission: to promote contemporary art and in-depth humanities thought']),  # Mission states it promotes contemporary art
    'theertha-artists-collective-colombo': (['contemporary'], ['in 2007 to show experimental and contemporary art', 'Programmes: international artist residencies and workshops']),  # Shows contemporary art; runs residencies.
    'thorvaldsens-museum': (['ancient', 'c19'], ["It has Thorvaldsen's own sculptures and models with his drawings", 'There are also art and coins from antiquity']),  # Thorvaldsen sculptures and art from antiquity.
    'tikhaya-studio-nizhny-novgorod': (['contemporary'], ['an archive of Nizhny Novgorod contemporary art from the early 2000s']),  # Artist-run studio with contemporary art archive
    'toi-m-ori-aotearoa-wellington': (['contemporary'], ['Charitable trust and national network of Māori artists', 'produces the Māori Art Market, a biennial event']),  # Network and biennial market of current Maori artists.
    'towner-eastbourne': (['modern', 'contemporary'], ["among them the broadest collection of Eric Ravilious's work", 'It hosted the Turner Prize 2023 (Studio International)']),  # Ravilious collection and Turner Prize 2023.
    'transmediale-berlin': (['contemporary'], ['Annual Berlin festival for art and digital culture']),  # annual festival of art and digital culture
    'transmission-gallery-glasgow': (['contemporary'], ['Past committee members include Douglas Gordon, Claire Barclay, Christine Borland']),  # Artist-run gallery run by living artists
    'usine-kugler-geneva': (['contemporary'], ['among its creation venues, with residencies, new-music concerts', "contemporary art exhibitions, festivals and children's workshops"]),  # Artists' studios, residencies, contemporary art exhibitions
    'uzbekistan-art-and-culture-development-foundation-tashkent': (['contemporary'], ['State cultural body in Tashkent that commissions the Bukhara Biennial', 'the Center for Contemporary Arts in Tashkent']),  # Commissions a biennial and runs contemporary arts centre.
    'v2-lab-unstable-media-rotterdam': (['contemporary'], ['Summer Sessions residencies for emerging artists began in 2009']),  # residencies for emerging media artists
    'vancouver-art-gallery': (['modern', 'contemporary'], ['Indigenous and Asia Pacific art, the Emily Carr bequest', 'and photography by Jeff Wall, Nan Goldin and Stephen Shore']),  # Emily Carr plus Wall, Goldin and Shore.
    'vasl-artists-association': (['contemporary'], ['Non-profit artist-run organisation with a residency, a small gallery']),  # Artist-run organisation with a residency and gallery.
    'venice-biennale': (['contemporary'], ['The 61st Art Exhibition, "In Minor Keys", curated by Koyo Kouoh']),  # Biennial exhibition of current art, 2026 edition
    'vyksa-festival-art-ovrag-vyksa': (['contemporary'], ['about 100 street-art and public-art works, an artist residency since 2017']),  # Street-art festival with artist residency.
    'western-front-vancouver': (['contemporary'], ['Current programmes are Media Art, New Music and Exhibitions, plus artist residencies']),  # Artist-run centre with media art and residencies.
    'whanki-museum-seoul': (['modern'], ['Kim Whanki (1913 to 1974), a first-generation Korean abstract painter']),  # Shows abstract painter Kim Whanki (1913 to 1974).
    'white-columns-new-york': (['contemporary'], ['artists who have not yet received wider critical, curatorial or commercial attention']),  # focus on emerging, under-recognised artists
    'whw-galerija-nova-zagreb': (['contemporary'], ['WHW Akademija, a free, independent study programme for young artists']),  # Curatorial collective with programme for young artists.
    'wits-art-museum-johannesburg': (['modern'], ['the Robert Hodgins, Sekoto and Walter Battiss collections']),  # Hodgins, Sekoto and Battiss, twentieth-century South Africans
    'yokohama-museum-of-art-yokohama': (['contemporary'], ['it reopened on 15 March 2024 with the 8th Yokohama Triennale']),  # hosted the Yokohama Triennale of current art
    'yorkshire-sculpture-park': (['contemporary'], ['a deer shelter converted into an installation by James Turrell']),  # Installation by James Turrell in the park
    'yyz-artists-outlet-toronto': (['contemporary'], ["Joanne Tod's Replications (Dark-Haired Girls) (1981)", "Paul Wong's Confused: Sexual Views (1984)"]),  # Shows of Tod and Wong, born 1950s.
    'zanabazar-museum-of-fine-art-ulaanbaatar': (['old', 'modern', 'contemporary'], ['Gombodorjiin Zanabazar (1635 to 1724), the first Jebtsundamba Khutuktu', 'Sharav\'s paintings "A Day in Mongolia" and "Airag Feast"', 'a solo show of more than 70 silk paintings by the master artisan']),  # Zanabazar works, Sharav paintings, living artisan show.
    'zolak-vilnius': (['contemporary'], ['coworking and residencies for artists and activists']),  # Residencies for artists, masterclass by living artist
    'zoma-museum-addis-ababa': (['contemporary'], ['Began as the Zoma Contemporary Art Center (ZCAC)', 'Co-founded by curator and anthropologist Meskerem Assegued and artist Elias Sime']),  # Contemporary art centre co-founded by Elias Sime.
    'zotov-centre-for-constructivism-moscow': (['modern'], ['The Beginning", a show of more than 300 works']),  # Constructivism show of 1920s works.
    'april-spring-friendship-art-festival': ('performing', None),
    'berliner-festspiele': ('mixed', None),
    'darwin-festival-darwin': ('mixed', None),
    'das-rote-wien-im-waschsalon-karl-marx-hof': ('history', None),
    'frank-lloyd-wright-houses-at-the-currier-museum': ('design', None),
    'fringe-world-perth': ('performing', None),
    'grassi-museum-fur-volkerkunde-zu-leipzig': ('history', None),
    'hong-kong-arts-festival': ('performing', None),
    'instituto-cubano-del-arte-e-industria-cinematograficos-icaic': ('photo', None),
    'interlochen-center-for-the-arts-interlochen': ('mixed', None),
    'international-friendship-exhibition': ('history', None),
    'isokon-gallery': ('design', None),
    'kimilsungia-and-kimjongilia-exhibition-hall': ('science', None),
    'korean-art-film-studio': ('photo', None),
    'kunstler-innenhaus-mousonturm': ('performing', None),
    'mansudae-art-theatre': ('performing', None),
    'mansudae-art-troupe': ('performing', None),
    'mit-media-lab-cambridge': ('science', None),
    'musee-du-quai-branly-jacques-chirac': ('history', None),
    'museum-funf-kontinente': ('history', None),
    'museum-of-the-future': ('science', None),
    'national-arts-festival': ('mixed', None),
    'nyu-tisch-school-of-the-arts-new-york': ('mixed', None),
    'park-avenue-armory': ('mixed', None),
    'perth-festival-perth': ('mixed', None),
    'ruhrtriennale': ('mixed', None),
    'serendipity-arts-festival': ('mixed', None),
    'three-revolutions-exhibition': ('history', None),
    'universidad-de-las-artes-de-cuba-isa': ('mixed', None),
    'vdnkh-exhibition-of-achievements-of-national-economy': ('history', None),
    'villa-majorelle': ('design', None),
}


# ---- Collection sentences added on 7 Dec 2026 ----
# The user, 7 Dec 2026: "research the nulls too". Each space below had no sentence about its collection. One was
# researched from a page opened that day, checked against that page (SLOP.md) and added to its overview; the entry
# quotes its opening words. These win over the rules: the checker read each sentence against its page, while the rules
# misread long ranges ("from the 12th to the early 20th century" gave the Prado modern art alone).
COLLECTION_BY_HAND = {
    'abc-no-rio-new-york': ('mixed', 'Its Punk/Hardcore Collective held weekly Saturday-afternoon matinees at Rivington'),
    'ackland-art-museum-chapel-hill': (['c19', 'modern', 'contemporary'], 'Its collection runs from European works such as Richard'),
    'aga-khan-museum': (['old'], 'The collection of about 1,200 objects covers more than'),
    'alserkal-avenue': (['contemporary'], 'Two of its contemporary art galleries, Gallery Isabelle van'),
    'art-gallery-of-alberta': (['c19', 'modern', 'contemporary'], 'Most of its works date from after the 1950s'),
    'art-gallery-of-ballarat-ballarat': (['old', 'c19', 'modern', 'contemporary'], 'Its collection spans works from the eighteenth century to'),
    'art-gallery-of-greater-victoria-victoria': (['old', 'contemporary'], 'The collection spans Asian, Canadian, Indigenous Canadian, decorative and'),
    'art-gallery-of-new-south-wales': (['old', 'c19', 'modern', 'contemporary'], 'It holds Australian art from the early 1800s, Asian'),
    'art-gallery-of-nova-scotia': (['old', 'c19', 'contemporary'], 'Its collection holds Nova Scotian, Canadian and international art'),
    'art-institute-of-chicago-chicago': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection spans more than 5,000 years, with Impressionist'),
    'art-siadziba-minsk': ('mixed', 'Between December 2011 and April 2012 it organised more'),
    'asian-art-museum-san-francisco': (['ancient'], 'Its more than 20,000 objects represent all major Asian'),
    'auckland-art-gallery-toi-o-t-maki': (['old', 'c19', 'modern', 'contemporary'], 'The collection runs from the Middle Ages to the'),
    'azerbaijan-national-museum-of-art': (['ancient', 'old', 'c19'], 'Its holdings run from antique works of the 4th'),
    'bard-college-annandale-on-hudson': ('mixed', 'The Hessel Museum has held solo exhibitions of Liam'),
    'belarusian-council-for-culture-rada-kultury-warsaw': ('mixed', 'It researches the needs of Belarusian cultural sectors, trains'),
    'birmingham-museum-of-art-birmingham': (['old', 'c19', 'modern', 'contemporary'], 'It holds Renaissance and Baroque works from the late'),
    'brukenthal-national-museum': (['old'], 'Its Art Galleries hold about 1,200 works from the'),
    'busan-museum-of-art-busan': (['modern', 'contemporary'], 'Its collections hold modern and contemporary art with a'),
    'cairns-art-gallery-cairns': (['modern', 'contemporary'], 'Its collection represents artists who live in, have cultural'),
    'calouste-gulbenkian-foundation': (['ancient', 'old', 'c19', 'modern'], 'Its museum holds about 6,000 items from Ancient Egypt'),
    'casa-tres-patios-medellin': (['contemporary'], 'It is a contemporary art centre for experimentation and'),
    'casco-art-institute': (['contemporary'], 'It presents artistic research and interdisciplinary projects, among them'),
    'centro-de-arte-la-estancia': ('mixed', 'It restored public works that had been vandalised or'),
    'christchurch-art-gallery': (['old', 'c19', 'modern'], 'Its painting collection centres on New Zealand art and'),
    'chrysler-museum-of-art-norfolk': (['old', 'c19', 'modern', 'contemporary'], 'American and European paintings and sculpture from the Middle'),
    'confederation-centre-of-the-arts-charlottetown': (['c19', 'modern', 'contemporary'], "Most of its gallery's holdings are contemporary Canadian art"),
    'cranbrook-art-museum': (['modern', 'contemporary'], 'The museum presents and collects the art, architecture, craft'),
    'crow-museum-of-asian-art': (['ancient', 'old', 'c19', 'modern'], 'Its collection covers art of Asia from 3500 BC'),
    'dar-al-athar-al-islamiyyah': (['old'], 'Its al-Sabah Collection covers arms and armour, calligraphy, carpets'),
    'denver-art-museum-denver': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collections include art of the Ancient Americas covering'),
    'el-museo-del-barrio-new-york': (['old', 'c19', 'modern', 'contemporary'], 'The collection spans more than 800 years of Puerto'),
    'fabrica-de-arte-cubano': ('mixed', 'It grew from a search that a group of'),
    'fokal-port-au-prince': ('mixed', "The Centre d'Art, one of its programmes, has kept"),
    'fondazione-prada': (['contemporary'], 'It shows contemporary art and culture, with solo shows'),
    'fundação-bienal-de-são-paulo-são-paulo': (['modern', 'contemporary'], 'The Bienal presents Brazilian and international contemporary art, and'),
    'gallerie-estensi': (['old'], 'The Galleria Estense shows paintings from the 14th to'),
    'georgian-national-museum-tbilisi': ('history', 'Its Simon Janashia Museum of Georgia traces Georgian material'),
    'getty-center-los-angeles': (['old', 'c19', 'modern', 'contemporary'], 'The museum holds pre-20th-century European paintings, drawings, illuminated manuscripts'),
    'gibbes-museum-of-art-charleston': (['old', 'c19', 'modern'], 'Its holdings include works by Henrietta Johnston, Jeremiah Theus'),
    'glenbow-calgary': (['c19', 'modern', 'contemporary'], 'Its art collection is mainly historical, modern and contemporary'),
    'grand-rapids-art-museum': (['old', 'c19', 'modern'], 'Its collection of about 5,000 works runs from the'),
    'guangdong-museum': ('history', 'Its ceramics display traces Chinese ceramics from the Neolithic'),
    'hampton-university-museum': (['c19', 'modern', 'contemporary'], 'Its second-floor galleries show 200 years of African American'),
    'hangar-barcelona': (['contemporary'], 'It supports artists in contemporary creation with technical, material'),
    'hayward-gallery-southbank-centre': (['contemporary'], 'It shows visual art from all periods but concentrates'),
    'hayy-jameel-jeddah': (['modern', 'contemporary'], 'Its Hayy Arts space shows curated exhibitions of Saudi'),
    'henry-moore-institute-leeds': (['modern', 'contemporary'], 'The Institute stages exhibitions of historical, modern and contemporary'),
    'holburne-museum-bath': (['old', 'c19'], 'Its collection holds 17th and 18th century silver and'),
    'instituto-tomie-ohtake': (['modern', 'contemporary'], 'Its exhibitions have included Salvador Dalí in 2014, Frida'),
    'iziko-museums-of-south-africa': ('mixed', 'Its South African National Gallery holds mainly Dutch, French'),
    'jordan-national-gallery-of-fine-arts': (['modern', 'contemporary'], 'Its collection of modern and contemporary art from countries'),
    'kamloops-art-gallery': (['modern', 'contemporary'], 'Its collection of historical and contemporary art by Canadian'),
    'kumu-art-museum-tallinn': (['old', 'c19', 'modern', 'contemporary'], 'Its main collection covers Estonian art from the 18th'),
    'kunsthalle-bielefeld-bielefeld': (['modern', 'contemporary'], 'The collection focuses on Expressionism, international sculpture and contemporary'),
    'kunsthalle-bremen': (['old', 'c19', 'modern', 'contemporary'], 'It holds European paintings from the 14th century to'),
    'lacma-los-angeles': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'The collection runs from antiquity to the present, from'),
    'le-confort-moderne-poitiers': ('mixed', 'Its exhibition room is given to contemporary art and'),
    'long-museum-shanghai': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its opening displays drew about 300 works from the'),
    'louvre-paris': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its eight departments, from Egyptian, Near Eastern, Greek, Etruscan'),
    'maat-lisbon': (['modern', 'contemporary'], 'The EDP Foundation Art Collection, started in 2000, holds'),
    'mackenzie-art-gallery': (['modern', 'contemporary'], "Its collection includes Auguste Rodin's The Kiss (1900), works"),
    'manege-central-exhibition-hall-st-petersburg': (['modern', 'contemporary'], 'It shows contemporary and retrospective Russian and international art'),
    'mansudae-overseas-project-group-of-companies-mansudae-overseas-projects-pyongyang': ('design', 'It builds monuments, statues and public buildings in the'),
    'milwaukee-art-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its nearly 35,000 works run from antiquity to the'),
    'mucsarnok': (['contemporary'], 'It holds temporary exhibitions of contemporary art as the'),
    'mudec': ('history', 'Its more than 9,000 objects from all continents include'),
    'museo-de-arte-latinoamericano-de-buenos-aires-malba': (['modern', 'contemporary'], 'The collection covers Latin American art from the start'),
    'museo-del-prado': (['old', 'c19', 'modern'], 'It holds European art from the 12th to the'),
    'museo-nacional-de-bellas-artes-de-la-habana-havana': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its Cuban building spans the 17th to 19th centuries'),
    'museo-soumaya': (['ancient', 'old', 'c19', 'modern'], 'Most of its works are European art from the'),
    'museo-thyssen-bornemisza': (['old', 'c19', 'modern'], 'Its collection spans eight centuries of European painting, from'),
    'museu-afro-brasil-emanoel-araujo': (['old', 'c19', 'modern', 'contemporary'], 'Its holdings run from the 15th century to the'),
    'museu-de-arte-popular': (['modern'], 'Much of its first collection came from ethnographic material'),
    'museu-nacional-d-art-de-catalunya-mnac': (['old', 'c19', 'modern'], 'It traces Catalan art from early medieval times to'),
    'museum-of-art-photography-map': (['old', 'c19', 'modern', 'contemporary'], 'Its more than 20,000 artworks, predominantly from the Indian'),
    'museum-of-fine-arts-budapest-hungarian-national-gallery': (['ancient', 'old', 'c19'], 'The Museum of Fine Arts holds non-Hungarian European art'),
    'museum-of-west-african-art-mowaa': (['contemporary'], "Its first exhibition, Nigeria Imaginary: Homecoming, expands Nigeria's pavilion"),
    'museum-rietberg': (['ancient', 'old'], 'Its collection runs from an Egyptian pair of figures'),
    'musée-dorsay-paris': (['c19', 'modern'], 'It holds mainly French paintings, sculpture, furniture and photography'),
    'musée-national-des-beaux-arts-du-québec-quebec-city': (['old', 'c19', 'modern', 'contemporary'], 'Its collection runs from the 16th century to the'),
    'nara-national-museum': (['old'], 'It holds Buddhist art, including images, sculpture and altar'),
    'national-art-museum-of-moldova': (['old', 'c19', 'modern'], 'Its Western European painting collection holds 235 works from'),
    'national-gallery-alexandros-soutzos-museum': (['old', 'c19', 'modern'], 'It holds Greek and European art from the 14th'),
    'national-gallery-london': (['old', 'c19'], 'Its more than 2,300 paintings date from the mid-13th'),
    'national-gallery-of-armenia-yerevan': (['old', 'c19', 'modern'], 'It holds Armenian art from medieval frescoes to 20th'),
    'national-gallery-of-art': (['old', 'c19', 'modern', 'contemporary'], 'Its collection traces Western art from the Middle Ages'),
    'national-gallery-of-australia': (['old', 'c19', 'modern', 'contemporary'], 'The collection ranges from Aboriginal and Torres Strait Islander'),
    'national-gallery-of-zimbabwe-harare': (['contemporary'], "It is dedicated to Zimbabwe's contemporary art and visual"),
    'national-museum-in-warsaw': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'The collection of about 830,000 Polish and foreign works'),
    'national-museum-of-fine-arts-of-chile-mnba': (['old', 'c19', 'modern', 'contemporary'], 'It holds mostly Chilean art from the colonial period'),
    'national-museum-of-women-in-the-arts': (['old', 'c19', 'modern', 'contemporary'], 'Its collection of art by women runs from the'),
    'national-portrait-gallery-london': (['old', 'c19', 'modern', 'contemporary'], 'It holds portraits of famous Britons from the Tudors'),
    'national-visual-arts-gallery': (['modern', 'contemporary'], 'Its permanent collection show NUSA, which ran through 2025'),
    'nevada-museum-of-art-reno': (['c19', 'modern', 'contemporary'], 'Its focus areas include contemporary art and the E.L.'),
    'new-orleans-museum-of-art-new-orleans': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection spans 5,000 years of art, including the'),
    'oakland-museum-of-california-oakland': (['c19', 'modern', 'contemporary'], 'The art collection holds more than 70,000 examples of'),
    'odesa-national-fine-arts-museum': (['old', 'c19', 'modern'], 'Its more than 10 thousand pieces include paintings of'),
    'ogden-museum': (['c19', 'modern'], 'It collects paintings, photographs, sculpture and crafts by artists'),
    'okura-museum-of-art': (['old'], 'It holds pre-modern Japanese and East Asian art, with'),
    'orange-county-museum-of-art-costa-mesa': (['modern', 'contemporary'], 'It concentrates on the art of California and the'),
    'owens-art-gallery-sackville': (['old', 'c19'], 'Its collection of paintings, photographs, prints, sculpture and multi-media'),
    'palm-springs-art-museum-palm-springs': (['modern', 'contemporary'], 'Its more than 24,000 objects include contemporary art, studio'),
    'papua-new-guinea-national-museum-and-art-gallery-port-moresby': ('history', 'Its ethnographic holdings include objects for music, body adornment'),
    'peabody-essex-museum': (['old', 'c19', 'modern'], 'Its Japanese holdings of about 18,300 objects are strongest'),
    'pennsylvania-academy-of-the-fine-arts': (['old', 'c19', 'modern', 'contemporary'], 'Its museum traces American art from the 1760s to'),
    'perm-state-art-gallery-perm': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection runs from ancient times to the present'),
    'phoenix-art-museum-phoenix': (['modern', 'contemporary'], 'Its collection covers American, Asian, European, Latin American and'),
    'pinacoteca-de-s-o-paulo': (['c19', 'modern'], 'The collection of more than twelve thousand pieces covers'),
    'pinacoteca-nazionale-di-bologna': (['old'], 'It holds Emilian paintings from the 13th to the'),
    'powerhouse': ('mixed', 'Its collection of design, applied arts, science and technology'),
    'printed-matter-new-york': ('books', "It distributes artist-run magazines as well as artists' books"),
    'pushkin-state-museum-of-fine-arts-moscow': (['ancient', 'old', 'c19', 'modern'], 'It holds Egyptian and classical antiquities, Byzantine icons and'),
    'pyongyang-university-of-fine-arts': ('mixed', 'Wikipedia calls it the foremost educational institute in North'),
    'queens-museum': (['c19', 'modern', 'contemporary'], 'It has shown the Neustadt Collection of Tiffany Glass'),
    'remai-modern': (['modern', 'contemporary'], 'Its holdings include 405 Picasso linocuts that Ellen Remai'),
    'rijksmuseum-amsterdam': (['old', 'c19', 'modern', 'contemporary'], 'Its collection of 1 million objects covers the years'),
    'san-antonio-museum-of-art': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its more than 30,000 objects span 5,000 years, with'),
    'san-jose-museum-of-art': (['modern', 'contemporary'], 'It shows modern and contemporary art, and its more'),
    'school-of-visual-arts-new-york': ('mixed', 'The school teaches art and design, including illustration, cartooning'),
    'seattle-art-museum-seattle': (['old', 'modern', 'contemporary'], 'The collection of about 25,000 pieces runs from Lucas'),
    'staatliche-kunsthalle-karlsruhe': (['old', 'c19', 'modern', 'contemporary'], 'Its collection holds works by mainly German, French, Flemish'),
    'state-hermitage-museum-spb': (['ancient', 'old', 'c19', 'modern'], 'Its more than three million items run from Paleolithic'),
    'state-hermitage-museum-st-petersburg': (['ancient', 'old', 'c19', 'modern'], 'It holds prehistoric artefacts from the Paleolithic to the'),
    'state-museum-of-arts-of-uzbekistan-tashkent': (['old', 'c19', 'modern'], 'Its Russian and Western art includes David Teniers the'),
    'state-tretyakov-gallery-moscow': (['old', 'c19', 'modern'], 'It holds Russian art from medieval icons such as'),
    'sursock-museum': (['c19', 'modern'], 'Its permanent collection holds paintings, sculpture and graphic art'),
    'tandanya-national-aboriginal-cultural-institute': ('mixed', 'It promotes Indigenous Australian visual art, music and storytelling'),
    'tel-aviv-museum-of-art': (['c19', 'modern', 'contemporary'], 'The collection centres on modern art of the first'),
    'telfair-museums-savannah': (['old', 'c19', 'modern'], 'The Telfair Academy shows 19th and 20th century American'),
    'teylers-museum': (['old', 'c19'], 'Its art holdings include works by Michelangelo, Raphael, Guercino'),
    'the-box-plymouth': (['ancient', 'c19', 'modern'], 'Its collections include over 150,000 natural history specimens, finds'),
    'the-drawing-center-new-york': (['old', 'c19', 'modern', 'contemporary'], 'It shows historical and contemporary drawing, from a 2011'),
    'the-metropolitan-museum-of-art-the-met': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection runs from the ancient Near East and'),
    'the-mint-museum': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'The collection runs from Ancient Americas objects spanning more'),
    'the-muse-multi-studios': (['contemporary'], 'Its Sudan Art Archive, launched in Cairo on 25'),
    'the-rooms-st-johns': (['modern', 'contemporary'], 'Its art gallery holds over 7,000 works, primarily post-1960'),
    'the-whitworth': (['old', 'c19', 'modern', 'contemporary'], 'The collection of watercolours, sculptures, wallpapers and textiles runs'),
    'triennale-milano': ('design', 'Its Museo del Design Italiano, opened on 8 April'),
    'uffizi': (['ancient', 'old'], 'It holds Italian Renaissance art and paintings from the'),
    'utah-museum-of-fine-arts': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection spans 5,200 years and includes European art'),
    'va-london': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection of over 2.8 million objects spans 5,000'),
    'walter-rozsi-villa': ('design', 'Its opening exhibition, Stages and Spaces: Modern Houses in'),
    'west-bund-museum': (['modern', 'contemporary'], 'Its semi-permanent shows trace 20th- and 21st-century art;'),
    'whitechapel-gallery': (['modern', 'contemporary'], 'Its exhibitions have included Jackson Pollock in 1958, a'),
    'whitney-museum-of-american-art': (['c19', 'modern', 'contemporary'], 'Its collection of more than 25,000 artworks by upwards'),
    'whw-galerija-nova-zagreb': (['modern', 'contemporary'], "Its exhibitions at Galerija Nova included Vlatka Horvat's Tvoja"),
    'winnipeg-art-gallery-qaumajuq-winnipeg': (['old', 'c19', 'modern', 'contemporary'], 'Its collection of over 24,000 works spans Canadian art'),
    'yale-university-art-gallery': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection runs from ancient times to the present'),
    'yemisi-shyllon-museum-of-art-lagos': (['ancient', 'old', 'c19', 'modern', 'contemporary'], 'Its collection runs from the pre-colonial period to the'),
    'ze-dos-bois-zdb-lisbon': ('mixed', 'It produces and shows contemporary art, with newly commissioned'),
    # The last 8 art spaces with no period, researched on 7 Dec 2026 (user: "research the last 8 undated ones too").
    'kaohsiung-museum-of-fine-arts-kaohsiung': (['modern', 'contemporary'], 'A 2023 show from its collection traced Greater Kaohsiung'),
    'frist-art-museum-nashville': (['c19', 'modern', 'contemporary'], 'Its exhibitions have ranged from The Impressionist Revolution: Monet'),
    'national-asian-culture-center-acc-gwangju': (['modern', 'contemporary'], "The Asia Culture Museum's permanent exhibition presents the experience"),
    'mansudae-art-museum-mansudae-art-studio-gallery-798-beijing': (['contemporary'], 'A 2023 exhibition there showed 45 oil paintings, ink'),
    'tainan-art-museum': (['modern', 'contemporary'], 'The families of Chen Cheng-po, Kuo Po-chuan, Hsu Wu-yung'),
    'center-for-cuban-studies': (['contemporary'], "Its exhibition Painting Their Lives shows Cuba's self-taught artists"),
    'palazzo-delle-esposizioni': (['ancient', 'modern'], 'Its exhibitions have included Vita Dulcis, on fear and'),
    'h-art-museum': (['modern', 'contemporary'], "Its exhibitions have ranged from Jan Dibbets's photographic work"),
}
