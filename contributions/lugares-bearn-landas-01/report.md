# 142 villages for the map, most of them in Béarn and the Landes

Made by Claude for the project on 26 December 2026. It gives a point to places that the database names and release 6.0.56 does not put on the map. They come above all from the cagot families of Béarn, the Landes and Gers. No person, event or claim changes.

## Result

| | |
|---|---|
| New places | 142 |
| Wordings that now lead to a place | 167 |
| Mentions they cover | 675 |
| Doubtful, with a confidence of 80 or less | 9 |
| Points compared with GeoNames (`checked` 1) | 42 |
| Looked for and not placed, with the reason | 57 |

## Sources of the points

- **GeoNames**, places of more than 500 people (npm package cities-500-structured 1.0.1, file cities500.txt). Licence: Creative Commons Attribution 4.0.
- **The official list of the communes of France**, geo.api.gouv.fr (npm package communes-lonlat 1.1.0). It gives the centre of the area of the commune, which can be a kilometre or two from the church.
- **Municipalities of Spain** (npm package spanish-cities-info 2.4.2, which says that it follows the INE).
- For names that changed: the history of the communes since 1943 (npm package @webgeodatavore/decoupage-administratif 0.8.1).

No coordinate comes from memory. Where GeoNames has the village, its point is used and `checked` is 1. Where only the official list has it, `checked` stays 0, although the name and the department agree.

## How each village was chosen

- "(Bearne)" was looked for only in Pyrénées-Atlantiques, "(Landas)" only in Landes, and "(Francia)" in Pyrénées-Atlantiques, Landes, Gers and Hautes-Pyrénées. One commune of that exact name: confidence 95.
- A village that is now part of a commune with a longer name takes the point of that commune, with a radius of 4 km and confidence 90: Bentayou is in Bentayou-Sérée.
- For names with more than one candidate, the record of the person and of the source in the database was read to choose. The documents themselves were not opened again.
- **Boulin is not the one in Hautes-Pyrénées.** The record of Isabé Christiane says "hoy Montsoué" and she sold to a woman of Saint-Sever, so it goes to Montsoué, in Landes.

## Doubtful

| Wording | Goes to | Confidence | Why |
|---|---|---|---|
| Arros (Francia) | L-arros-francia | 50 | también puede ser el Arros de Asasp-Arros o el de Larceveau-Arros-Cibits. |
| Castéra (Francia) | L-castera-francia | 60 | hay otros Castéra en Hautes-Pyrénées (Castéra-Lou, Castéra-Lanusse) y en Gers. Este es el de Bearne y está junto a Montaner. |
| Larreule (Francia) | L-larreule-francia | 70 | hay otro Larreule en Hautes-Pyrénées, también cerca de Montaner. La lista es de Bearne. |
| Maubec (Francia) | L-maubecq-francia | 75 | lo proponemos por el nombre y porque está junto a Montaner, donde era la obra. |
| Sainte-Christie (Francia) | L-sainte-christie-d-armagnac-francia | 70 | hay otra Sainte-Christie cerca de Auch. Esta es la que está junto a Averon y Sabazan, los pueblos de los demás carpinteros de 1700. |
| Séméac (Francia) | L-semeacq-francia | 70 | Para la lista de Bearne de 1379, dudoso: hay otro Séméac junto a Tarbes, en Hautes-Pyrénées. |
| El Pobo (Aragón) | L-el-pobo-teruel | 70 | la fuente habla de la tierra de Albarracín, y hay otro Pobo, el de Dueñas, en Guadalajara. |
| Urroz (Navarra) | L-urroz-navarra | 50 | puede ser Urroz, junto a Santesteban, o Urroz-Villa, junto a Aoiz. |
| Mazparrota (Baja Navarra) | L-masparraute-francia | 80 | Se parece al nombre de Masparraute, en Mixe. Lo proponemos por el nombre. |

## Not placed

| Wording | Mentions | Reason |
|---|---|---|
| A Bobadela (Ourense) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Aas (Francia) | 1 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Anauz (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Apat (Baja Navarra) | 5 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Arlés (Francia) | 1 | La fuente dice Arles, sin más. Puede ser la ciudad de Provenza o Arles-sur-Tech, en el Rosellón. |
| Arrieta (Baja Navarra) | 2 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Barcia (Valdés, Asturias) | 4 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Barinques (Francia) | 1 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Bespén (Huesca) | 2 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Carrascosa del Campo (Cuenca) | 3 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Corias (Asturias) | 12 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Cubiet (Baja Navarra) | 2 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Cézérac (Francia) | 1 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Durana (Álava) | 2 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Echauz (Baja Navarra) | 3 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Echávarri (Navarra) | 4 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Estiron (Francia) | 1 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Garzáin (Navarra) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Genestoso (Cangas del Narcea, Asturias) | 10 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Geüs (Francia) | 1 | Puede ser Géus-d'Arzacq o Geüs-d'Oloron, los dos en Bearne. |
| Grimaldo (Cáceres) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Harriette, en Cize (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Ibar, en Ostabarret (Baja Navarra) | 2 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Ibero (Navarra) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Idocin (Navarra) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Ieralarre (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Irumberri, casa de la Reclusa (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| La Bastide (Francia) | 2 | Hay muchas La Bastide y la lista de 1379 no dice cuál. |
| La Font d’en Carròs (Valencia) | 1 | No aparece con este nombre en la lista de municipios que usamos ni en GeoNames. Falta buscarlo en el Nomenclátor del IGN. |
| Larzábal (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Le Leu (Francia) | 2 | No está con este nombre en la lista de municipios. Le Leuy, en Landes, se parece, pero la lista es de Bearne. |
| Loriana (Asturias) | 2 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Mauco (Francia) | 3 | Hay dos pueblos vecinos, Haut-Mauco y Bas-Mauco (Landes), y la fuente no dice cuál. |
| Mondújar (Almería) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Montbert (Francia) | 16 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Mora (Málaga) | 1 | No hay ningún municipio con ese nombre en Málaga, y la Gaceta puede tener una errata. |
| Mortera (Cantabria) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Ostibar (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Palau-sacosta (Girona) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Peraleda (Extremadura) | 1 | Hay dos: Peraleda de la Mata (Cáceres) y Peraleda del Zaucejo (Badajoz). |
| Pereira de Nogueira de Ramuín (Ourense) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Posadilla de la Vega (León) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Resullo (Asturias) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Robledo de Losada (León) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Saint-Cricq (Francia) | 1 | Hay varios Saint-Cricq en Landes, Bearne y Gers. El único que se llama así sin más está en Gers, lejos del documento, que es de Bearne. |
| Saint-Pierre-de-Lier (Francia) | 1 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Saint-Vincent-de-Xaintes (Francia) | 2 | No está en la lista de municipios de Francia ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en un diccionario de topónimos. |
| Saint-Étienne-d’Orthe (Francia) | 1 | Es un municipio de Landes (código 40256), pero ninguna de las dos listas da su punto. |
| San Esteban de Landibar (Baja Navarra) | 1 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| San Juan de la Magdalena (Baja Navarra) | 3 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| San Julián (Baja Navarra) | 2 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| San Pedro de Irumberri (Baja Navarra) | 4 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| San Pelayo (Baja Navarra) | 13 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |
| Serón de Nágima (Soria) o Serón (Almería) | 0 | La fuente no dice cuál de los dos. |
| Soule (Francia) | 1 | Es una comarca y no un pueblo. Las listas de municipios no la traen. |
| Tarfe (Granada) | 1 | No está en la lista de municipios de España ni en GeoNames (pueblos de más de 500 habitantes). Falta buscarlo en el Nomenclátor del IGN. |
| Yoldi (Baja Navarra) | 2 | El nombre viene de la lista latina de 1519 o de un registro parroquial, y no se ha identificado con ningún municipio de hoy. |

## Not tried

177 other wordings have no point either. They are stretches of sea, roads, courts, unread names or towns with no province: "Goeon"; Aguilar; Alanzo; Alcira/Carlet; Almisiviam (quizá Massawa, Eritrea); Alpujarras; Apulia, reino de Nápoles; Aragón, Valencia, Murcia y la Mancha; Arcos; Arlés; Aspomasturia; Axeguer (sin identificar); Balnuso de Ventas; Belgrado; Bernago; Bernago [sic]; Boona (Turquía); Bosnia; Burguillo; Camino de Cazaza; Camino de Melilla a Cazaza; Candamuela; Cansas; Castellar; Castilla la Vieja; Castroverde; Cañete; Ceregüelo; Coabyta, término de Trujillo (Honduras); Coll de Balaguer (Tarragona); Corona de Aragón; Criguelo; Cuevas; El Fondillo (Tejeda); El Portichuelo; En casa de sus otras hijas; En el mar, hacia La Habana (Cuba); Espinosa; Espá de Goyol; Estados de Venecia; Fuente Aranda; Gacetun; Gerigüelo; Golfo de San Lúcar; Granja de San Nicolás de Monte Negro, reino de Nápoles; Hermosilla, reino de Castilla; Horzales; Huerta; Humanes; Humanes [OCR]; India de Portugal; Indias de Portugal; Italia, en el Algarve de Portugal; Juzgado del partido (ver imagen); La Parrilla; Labrada; Las Navas; Las Pueblas; Las casas del Estudio de Perpiñán y otros lugares de la villa; Los Alumbres Nuevos; Mar de Ibiza; Mar de Mallorca; Mar entre Alicante y Calpe; Mar entre Alicante y Mallorca; Mar entre Alicante y Orán; Mar entre Barcelona y Orán; Mar entre Cerdeña y Sicilia; Mar entre Córcega y Cerdeña; Mar entre Gran Canaria y Cádiz; Mar entre Ibiza y Mallorca; Mar entre Menorca y Barcelona; Mar entre Málaga y Alicante; Mar entre Málaga y Melilla; Mar entre Orán y Málaga; Mar entre Tarragona y Tortosa; Mar entre Valencia y Orán; Mar entre el Peñón de Argel y Barcelona; Maxones (diócesis de Jaca); Mazerembraz; Medina; Megrillan; Meneses; Molins; Montalbà (Urgell, Lleida); Montblanc (Tarragona) o Montalbán (Teruel); Moseside; Munguía; Naligua, provincia de Nagarando; Nao Santa María del Espinar; Nicaragua; Nilles; Nueva España; Nystega; Ocendo; Olmedo /Arnedo; Olvaina; Palma; Peñaranda; Plasençia en Françia; Poumbo (África central); Pozuelo; Punta de Cangrejos; Regimiento de Soria (militar); Renedo; Retamar; Río Eva, Aragón; San Martín de Piedrafita; San Miguel do Campo; San Román; San Vicente; San Vicente de Onís; Sant Cebrià de la Móra; Santa Elena; Santa Engracia; Santa María; Santa María de Castro; Santa María de Mari, Galicia; Santafé; Sardin (Turquía); Saucedo; Segura/Montalbán; Sierra de Espadán (Castellón); Tedelis; Tespusteca; Teçuatega; Tierra del Preste Juan (Etiopía); Tornadizos; Torno; Torralba; Torre del Campo , partido de Pozoblanco; Torres; Una de las primeras casas de la gente de la Calle fuera de su barrio, en la parroquia de San Miguel de Palma; Vellado; Venta del Caldero, Asturias; Ventosilla; Viatos; Villanueva , domiciliado; Villareal; Villaviciosa; Yntycalpa; Zarza [ilegible]; Zarza de; [Almazán o Soria; no visible]; [Cifuentes o Guadalajara; no visible]; [OCR «Rama La, Lkna»; dudoso]; [dudoso] Alcalá; [juzgado militar]; [juzgado no leído]; [no visible]; [prov. Granada/Jaén; no leído]; ausente; guesta [?], reino de Granada; juzgado no leído; los Marybios; mayl [?], en la Alpujarra; noticia (Guardia urbana); tierra de moros; un lugar cerca de Ourense; unas islas de Portugal, sin nombre; venta de las Crucetas (Albacete); «Albora»; «Andéonavita»; «Ariñon»; «Buega» [OCR]; «Carla de la Sierra»; «Criguelo»; «Cubacarriel»; «Cumbaya »; «Saball del Duque»; «Símela»; «Símela» [OCR]; «Teleda»; «Torre de Velasco Pedro»; «Zernincun»; «nacionalidad hebrea»; «una de las Pueblas»; Álvaro.

## What this does not prove

- That a document means this village and not another of the same name. The confidence says how sure we are.
- That the village stood on the same spot then.
- No map was opened, and the dictionary of place names of Paul Raymond for Béarn and the Nomenclátor of the IGN were not read. They are the next step for the names not placed.
