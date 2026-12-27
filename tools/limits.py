"""The table of limits: outside them an entry is hardly true. Always a warning, never an error: the past surprises, and a reader who is sure goes on.
To add a limit, add a line here. sense.py reads this table with one rule for each part."""
# name of a group: first and last year in which it is likely in our papers (None = no limit)
GROUP_YEARS={'COM.GITANO':(1415,None),'REL.PROTESTANT':(1520,None),'REL.MORISCO':(1500,1800),'REL.MUDEJAR':(None,1526),'REL.CONVERSO':(1380,1900),'COM.XUETA':(1500,None),'LEG.ENSLAVED':(None,1886),'LEG.FREED':(None,1900),'LEG.GALLEY_CONVICT':(1400,1803),
 'DIS.AGERMANADO':(1519,1535),'DIS.COMUNERO':(1520,1535),'ORI.INDIGENOUS':(1493,None),'HEA.BUBAS':(1493,None),'REL.PENANCED':(1230,1834)}
# whoever speaks or tries: years in which they exist
SPEAKER_YEARS={'inquisition':(1478,1834)}   # the tribunal founded in Castile. Elsewhere there were others, and older
INQUISITION_COUNTRIES={'España','México','Perú','Colombia'}
OFFENCE_YEARS={'protestantism':(1520,None),'secret_islam':(1500,1800)}
SOURCE_YEARS={'gazette':(1618,None),'press':(1700,None)}   # kinds of paper
SLAVERY_IN_SPAIN=1837   # the end of slavery in the peninsula; in Cuba and Puerto Rico it lasted longer
AMERICA=('México','Panamá','Venezuela','Perú','Chile','Colombia','Guatemala','República Dominicana','Cuba','Ecuador','Nicaragua','Brasil','Puerto Rico','Argentina','Trinidad y Tobago','El Salvador','Honduras','Bolivia','Paraguay','Uruguay','Costa Rica','Estados Unidos','Jamaica','Haití')
FIRST_IN_AMERICA=1492; FIRST_IN_PHILIPPINES=1521
LASHES=400   # the highest sentences known to us are of 200 or 300
KM_A_DAY=120   # by post horse or with a good wind; from 1850 there are trains
AGE_CONVICTED=9; AGE_MOTHER=12; AGE_FATHER=13; AGE_TRADE=5
MEN_ONLY_PENALTIES={'galleys','military_service'}; MEN_ONLY_OFFENCES={'solicitation'}
PRESENT={'was_in','resides_in','signature','marriage','baptism','birth','death'}
OLDEST=100; OLDEST_MOTHER=55   # beyond these ages, rather another person
AGE_ROLE={'judge':18,'witness':7,'convicted':9,'signatory':12,'countersigner':12,'enforcer':16}; AGE_STAY={'professed':12}
OLD_PAPERS={'case_file','letter','royal_order','parish_entry','gazette','press'}; LATE=2   # kinds of paper that do not tell what came after them, and the years we forgive
UNIT_YEARS={'peseta':1700,'euro':2002,'maravedi_de_plata_nueva':1642}
WAGE={'ducado':100000,'real':1000000,'maravedi':40000000,'peseta':100000}
YEARS_SERVED=30; LONGEST_STAY=75; LONGEST_CASE=100; PEOPLE=40000000
OF_PEOPLE={'affected','present','tried','convicted','sentenced_to_death','executed','reconciled','died','injured','expelled','imprisoned','captured','enslaved'}; NOT_PEOPLE={'league','day','year','month','km','house','town','lash'}
MODERN_WORDS=r"\b(?:homosexual(?:es|idad)?|heterosexual(?:es)?|lesbianas?|gays?|transexual(?:es)?|transgenero|bisexual(?:es)?|queer|marginad[oa]s?|marginal(?:es|idad)?|exclu(?:ido|ida)s? social(?:es)?|esquizofrenic[oa]s?|esquizofrenia|psicotic[oa]s?|depresion|autis(?:ta|mo)|etnias?|etnic[oa]s?|raciali[sz]ad[oa]s?|racistas?|racismo|genocidio|antisemita|antisemitismo|disidentes? sexual(?:es)?|trabajador[ae]s? sexual(?:es)?|violencia de genero|patriarcado|subaltern[oa]s? social(?:es)?|minorias? etnicas?)\b"
WOMENS_TRADES=r"abadesa|monja|nodriza|comadrona|partera|lavandera|costurera|hilandera|priora"
