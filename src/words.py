"""영타로 해석해도 완성형 한글이 되는 영단어. 여러 단어 중 잘못 친 단어를 고를 때 사용한다."""

# 한글로 바꾸면 쓰이지 않는 말이 되므로 항상 영단어로 본다 (the = 솓, check = 촏차)
ENGLISH_WORDS = frozenset("""
abc abraham abs absent ai aid air aka ala alabama alan alarm alaska alexis alright also alt alto
always am amd amen amend amendment american americans ana anchor ancient and andale andy angel
angela angels angie angle angry ansi ant anti antigua antique antivirus anxiety apache apr apt audi
audit auditor aug auth authentic author authority auto autos aye cbs chair chairman chan chang chaos
chap chapel charity charm charms cheap check checks cheek chem chen cheque chevy cho chorus chosen
chown chris christian christians ci cia ciao cir circle circus cisco citizen citizens city civic
clan clarity clark clarke claudia clay clean clerk cm cmd cms coach coal cock coral cork corn corp
corps corridor cos cosmetic cow cue curl cursor curtis custody cut cycle dhcp dial diana diane diary
dick dicke didn die diego dig digit digital dirt dirty disco dish disk disks disney disturb ditch
div dividend dizzy django dna doc dock doctor dod doe doesn dog dot dow down downtown dozen dozens
dual duck due dug durham dutch duty ebay eight element elena elvis enb endif eng england ent entity
entry env envy epa eugene eur euro euros eye field fifo fifth fifty fig fight figma finn firm firms
fish fit fix flag flame flash flask flavor flesh foam focal focus fog foreign forgiven forgot fork
form formal forms fort forth forty foto fotos fox fuck fuel fur fuzzy gba ghana ghz giant gif gift
gig girl girlfriend girls gis git gitlab given glen gmc gmt goal goals gosh gospel got gotcha goto
gps guam guru gut quantity que queen queens queensland query queue rich rick rico rifle rig right
risk risks ritual rival rob rock rocks rodney rogue rory rosie rot row rpc rpg rub rudy rug rural
rush russia russian russians rusty ruth ryan shadow shake shame shane shanghai shape shark sharks
sharp shawn she sheep shelf sherman shock shoe short shot show shown sic sick sie siemens sig sigh
sighs sight sigma sign signal signals signs sir siren sirens sis sit sitemap six sixth slack slams
slap sleep sleeps slept smack smash smtp snack snake snap snapshot sneak soa soak soap soc social
society socks sofa soft sorrow sorry sort sox spa spam span spark spatial speak speaks special
specials specialty specific specify spend spent sperm spray sub such suck sucks sudan sudo sue
sufficient sur surgical surname survival survivor susan sydney syria sys tba thai than the their
them theme then theorem theory thermal thesis they throttle throw thrown thru tick ticks tie tight
tissue titans title today toe torch torn total totals towel towels town towns toxic tub tue turkey
turn turns turtle tutorial tutorials via vic victor victoria victorian victory video videos vietnam
viral virtual virtue virus visit visitor visual vital vocal vocals vodka vpc vue whale wheel
wheelchair wheels when who whoa widow width wifi wish wit witch with works world worm worn worry
worth wow xhtml xml zoe zus
""".split())

# 한글로도 쓰이는 말이 되어 앞뒤 단어를 봐야 한다 (go = 해, end = 둥, god = 행)
AMBIGUOUS_WORDS = frozenset("""
an db did dir dns do dos end for go god rod so sock to work
""".split())
