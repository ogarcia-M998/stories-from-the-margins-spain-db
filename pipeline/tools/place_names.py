"""names(en): the English names of places inside our English texts, so that they say the same as the map ("Seville", not "Sevilla").
Only where the word is a place in an English sentence. It stays in Spanish inside a Spanish name ("Juana de Aragón", "Audiencia de Sevilla"), after a surname or first name, and between quotation marks.
build.py runs it over our own English columns, and over no words of a document. Written on 29 December 2026, with the names of pipeline/schema/place-names-en.json."""
import re
NAMES={'Sevilla':'Seville','Aragón':'Aragon','Navarra':'Navarre','Castilla':'Castile','Cataluña':'Catalonia','Catalunya':'Catalonia','Andalucía':'Andalusia','Perpiñán':'Perpignan','Túnez':'Tunis','Bugía':'Béjaïa','Orán':'Oran','Argel':'Algiers','Egipto':'Egypt','Tetuán':'Tetouan',
'San Juan de Luz':'Saint-Jean-de-Luz','Berbería':'Barbary','Joló':'Jolo','Cerdaña':'Cerdanya','Francia':'France','España':'Spain','Mequinez':'Meknes','Oporto':'Porto','Libia':'Libya','Cebú':'Cebu','Lisboa':'Lisbon','Bearne':'Béarn','Tremecén':'Tlemcen','Rosellón':'Roussillon','Alguer':'Alghero',
'Malaca':'Malacca','Leiría':'Leiria','Turquía':'Turkey','Nápoles':'Naples','Cerdeña':'Sardinia','Burdeos':'Bordeaux','Marsella':'Marseille','Génova':'Genoa','Venecia':'Venice','Roma':'Rome','Londres':'London','Amberes':'Antwerp','Bruselas':'Brussels','Inglaterra':'England','Italia':'Italy','Marruecos':'Morocco','Argelia':'Algeria','Tánger':'Tangier','Trípoli':'Tripoli','La Habana':'Havana','Damasco':'Damascus','Flandes':'Flanders','Brasil':'Brazil','México':'Mexico','Turín':'Turin','Milán':'Milan','Gascuña':'Gascony','Braganza':'Bragança'}
WITH_THE={'Indias':'Indies','Canarias':'Canary Islands','Filipinas':'Philippines','Baleares':'Balearic Islands','Antillas':'Antilles'}
WHOLE=[('Nueva Andalucía','New Andalusia'),('New Andalucía','New Andalusia'),('Castilla la Vieja','Old Castile'),('Castilla la Nueva','New Castile'),('Castilla y León','Castile and León'),('Castilla-La Mancha','Castile-La Mancha'),('Baja Navarra','Lower Navarre'),('Lower Navarra','Lower Navarre'),('Egipto Menor','Little Egypt'),('Nueva España','New Spain'),('New España','New Spain')]
# Before the word: an English word, or a stop. A Spanish one means that the whole name is Spanish. A capital means that it may be a surname
# Not in the list, because they are also names of people or of other places: Sicilia, Florencia, Polonia, Constantina, Bayona, San Agustín, Santo Tomé. Nor Vizcaya, which the map calls Bizkaia
ENGLISH='(?i:a|an|names|named|entering|of|in|to|from|at|near|between|and|or|for|by|through|across|towards|toward|via|around|outside|inside|within|into|with|than|as|the|all|over|throughout|beyond|leave|leaves|left|leaving|reach|reaches|reached|reaching|cross|crosses|crossed|until|against|on|is|was|were|are|not|but|that|then|also|both|where|when|visited|visits|entered|enters|besides|except|including|like|even|only|if|after|before|since|about)'
QUOTED=re.compile(r'«[^«»]*»|“[^“”]*”|"[^"]*"')
AZAMOR=re.compile(r"(?i:(?<=native of )|(?<=was from )|(?<=woman from )|(?<=captured in )|(?<=captive in )|(?<=born in ))Azamor\b")   # also what a man was called, Juan de Azamor: only these words say that it is the town
def _swap(t):
    t=AZAMOR.sub('Azemmour',t)
    def one(es,en,t,the=False):
        w=re.escape(es)
        after=r"(?![\w-])(?! (?:de|del|la|las|los|el)\b)"+(r'(?! (?:people|persons?|wom[ae]n|m[ae]n|girls?|boys?|famil|communit|groups?|child|origin|population|minorit|identit|histor|studies))' if es=='Roma' else '')   # "Roma people" are not the city
        if the:
            t=re.sub(rf'\b({ENGLISH}) the {w}{after}',lambda m:f'{m[1]} the {en}',t)
            return re.sub(rf'\b({ENGLISH}) {w}{after}',lambda m:f'{m[1]} {en}' if m[1]=='the' else f'{m[1]} the {en}',t)
        t=re.sub(rf'\b({ENGLISH}) {w}{after}',lambda m:m[0] if m[1].lower() not in('from','in','to','at','near','a','an') and re.match(r' [A-ZÁÉÍÓÚÑ][a-záéíóúñ]+',t[m.end():]) else f'{m[1]} {en}',t)
        # the first word of a text that tells what a place does: "Navarra lets eight gitanos stay"
        t=re.sub(rf'(?:^|(?<=[.!?] )|(?<=\n)){w}(?= [a-z])(?! (?:de|del|la|las|los|el|y|e)\b)',en,t)
        # after a stop, in a list of places: "Valencia, Aragón and Murcia"; "born in Écija, Sevilla"
        return re.sub(rf'((?:^|[.;:,(\[/–—]\s?|\n)){w}(?=[*,.;:)\]/–—]|$| and | or | in \d| on \d| \d{4}\b| \(|’s|\'s)',lambda m:m[1]+en,t)
    for es,en in WHOLE:
        if es in t: t=re.sub(rf"(?<!\bde )(?<!\bdel )(?<!\ben )\b{re.escape(es)}\b(?! de\b)",en,t)
    for es,en in NAMES.items():
        if es in t: t=one(es,en,t)
    for es,en in WITH_THE.items():
        if es in t: t=one(es,en,t,True)
    return t
def names(en):
    out=[];i=0
    for m in QUOTED.finditer(en): out+=[_swap(en[i:m.start()]),m[0]]; i=m.end()
    return ''.join(out)+_swap(en[i:])
