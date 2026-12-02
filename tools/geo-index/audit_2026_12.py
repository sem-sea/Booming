# -*- coding: utf-8 -*-
"""Categoriecheck B2B GEO Index (2 december 2026).

Per bedrijf: wat het bedrijf echt doet, of de categorie ("cat") en sector in companies.json kloppen,
en een voorstel voor de januari-editie. Schrijft tools/geo-index/audit-2026-12.csv.

Oordeel:
  Ja     categorie past bij wat het bedrijf doet
  Deels  categorie is te breed of te smal, of het bedrijf doet meer
  Nee    categorie past niet: AI krijgt een vraag die niet bij het bedrijf hoort
  Check  bedrijf is overgenomen, gefuseerd of van koers veranderd
Extra kolommen: enige bedrijf in zijn categorie, en of de naam alleen streng geteld wordt (strict).
"""
import collections, csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COMP = json.load(open(os.path.join(ROOT, 'wp-content/themes/booming-venture/blocks/geo-index/companies.json')))

# naam: (wat het bedrijf doet, oordeel, voorstel januari, bron)
NL = {
 'Nobian': ('Zout, chloor en loog voor de chemische industrie', 'Ja', '', ''),
 'Teijin Aramid': ('Aramidevezels (Twaron) voor auto, luchtvaart, bescherming en kabels', 'Nee', 'Categorie "producent van hoogwaardige vezels" of naar sector textiel/vezels', 'https://en.wikipedia.org/wiki/Teijin_Aramid'),
 'Arlanxeo': ('Synthetisch rubber voor banden, auto, bouw en industrie', 'Nee', 'Categorie "producent van synthetisch rubber"', 'https://www.arlanxeo.com/en/products'),
 'Corbion': ('Melkzuur, conservering voor voeding en biobased plastic (PLA)', 'Ja', '', ''),
 'Avantium': ('Technologie voor plantaardige plastics (PEF)', 'Ja', '', ''),
 'dsm-firmenich': ('Ingrediënten voor voeding, gezondheid, geur en smaak', 'Ja', '', ''),
 'Avebe': ('Zetmeel en eiwit uit aardappelen voor voeding en industrie', 'Deels', 'Categorie "producent van aardappelzetmeel en -eiwit", of laten staan', ''),
 'Nouryon': ('Specialty chemicals voor industrie en consumentenproducten', 'Ja', '', ''),
 'Holland Colours': ('Kleurstoffen en additieven voor kunststoffen (bouw, verpakking)', 'Nee', 'Categorie "leverancier van kleurstoffen voor kunststoffen"', 'https://craft.co/holland-colours'),
 'AkzoNobel': ('Verf en coatings', 'Ja', 'Enige in categorie: concurrent toevoegen of categorie verbreden', ''),
 'NXP Semiconductors': ('Chips voor auto en industrie', 'Ja', '', ''),
 'Nexperia': ('Discrete halfgeleiders en logic-chips', 'Ja', '', ''),
 'Nedap': ('RFID en toegangscontrole, retail, veehouderij en zorgsoftware', 'Deels', 'Enige in categorie; bedrijf heeft meerdere markten. Kies de grootste markt of verbreed', ''),
 'Alfen': ('Netapparatuur, laadpalen en energieopslag', 'Ja', '', ''),
 'Heliox': ('Snellaadsystemen voor elektrische bussen en trucks; sinds 2024 onderdeel van Siemens', 'Check', 'Categorie "snellaadsystemen voor bussen en trucks"; afwegen of Heliox als onderdeel van Siemens in de lijst blijft', 'https://press.siemens.com/global/en/pressrelease/siemens-acquires-heliox-specialist-ebus-and-etruck-fast-charging-solutions'),
 'Philips': ('Zorgtechnologie: beeldvorming, monitoring en diagnostiek', 'Ja', 'Enige in categorie: concurrent toevoegen of categorie verbreden', ''),
 'Signify': ('Verlichting en lichtsystemen voor bedrijven', 'Ja', 'Enige in categorie', ''),
 'Prodrive Technologies': ('Elektronica, voedingen en motion-systemen voor hightech', 'Ja', '', ''),
 'Neways': ('Ontwikkeling en productie van elektronica (EMS)', 'Ja', '', ''),
 'Sioux Technologies': ('Ontwikkeling en assemblage van hightech: software, elektronica, mechatronica', 'Ja', '', ''),
 'Demcon': ('Hightech systemen en medische apparatuur op maat', 'Ja', 'Enige in categorie: NTS Group en KMWE toevoegen', ''),
 'ASM International': ('Depositie-apparatuur voor chipfabrieken', 'Ja', '', ''),
 'Besi': ('Assemblage-apparatuur voor halfgeleiders', 'Ja', '', ''),
 'Aalberts': ('Installatiesystemen, flow control en materiaalbehandeling', 'Ja', 'Enige in categorie', ''),
 'ASML': ('Lithografiemachines voor chipfabrikanten', 'Deels', 'Enige in categorie: samenvoegen met ASM International en Besi ("apparatuur voor chipproductie")', ''),
 'Vanderlande': ('Automatisering voor warehouses, pakketsortering en bagage', 'Ja', 'Enige in categorie', ''),
 'Lely': ('Melkrobots en stalautomatisering', 'Ja', 'Enige in categorie', ''),
 'Meyn': ('Machines voor pluimveeverwerking', 'Ja', '', ''),
 'Moba': ('Machines voor het sorteren en verpakken van eieren', 'Ja', '', ''),
 'Rademaker': ('Productielijnen voor brood en banket', 'Ja', '', ''),
 'Royal IHC': ('Bagger- en offshoreschepen', 'Ja', 'Enige in categorie', ''),
 'VDL Groep': ('Bussen, toelevering en industriële systemen (conglomeraat)', 'Deels', 'Enige in categorie; kies bussen of toelevering', ''),
 'Nooteboom': ('Opleggers voor zwaar transport', 'Ja', '', ''),
 'Broshuis': ('Opleggers voor zwaar transport', 'Ja', '', ''),
 'Terberg Special Vehicles': ('Terminaltrekkers en speciale voertuigen', 'Ja', '', ''),
 'Defenture': ('Militaire voertuigen', 'Ja', '', ''),
 'Fokker Services Group': ('Onderhoud, onderdelen en engineering voor vliegtuigen en helikopters', 'Deels', 'Enige in categorie; onderhoud is eigenlijk reparatie, geen bouw. Laten staan of andere sector', ''),
 'Ferus Smit': ('Scheepswerf voor vrachtschepen', 'Ja', 'Enige in categorie: Royal Bodewes en Thecla Bodewes toevoegen', ''),
 'Damen Shipyards': ('Scheepswerf voor werk- en marineschepen', 'Ja', 'Enige in categorie', ''),
 'DAF Trucks': ('Vrachtwagens', 'Ja', 'Enige in categorie', ''),
 'Gasunie': ('Gas- en waterstofinfrastructuur', 'Ja', 'Enige in categorie', ''),
 'Eneco': ('Energieleverancier voor huishoudens en bedrijven', 'Ja', '', ''),
 'Essent': ('Energieleverancier voor huishoudens en bedrijven', 'Ja', '', ''),
 'Greenchoice': ('Groene energie voor huishoudens en bedrijven', 'Ja', '', ''),
 'Vandebron': ('Groene energie van lokale producenten, ook zakelijk', 'Ja', '', ''),
 'Scholt Energy': ('Energieleverancier voor bedrijven', 'Ja', '', ''),
 'TenneT': ('Beheer van het hoogspanningsnet', 'Ja', 'Enige in categorie: samenvoegen met netbeheerders', ''),
 'Alliander': ('Regionaal netbeheer stroom en gas (Liander)', 'Ja', '', ''),
 'Stedin': ('Regionaal netbeheer stroom en gas', 'Ja', '', ''),
 'Enexis': ('Regionaal netbeheer stroom en gas', 'Ja', '', ''),
 'Kramp': ('Groothandel in onderdelen voor landbouw- en tuinmachines', 'Ja', 'Enige in categorie', ''),
 'Van Leeuwen Buizen': ('Stalen buizen, fittingen en buisdelen voor industrie en energie', 'Deels', 'Categorie "leverancier van stalen buizen en buisdelen"', 'https://www.vanleeuwen.com/markets/pipelines/showcases-pipelines'),
 'Samskip': ('Multimodaal containervervoer in Europa', 'Ja', 'Enige in categorie', ''),
 'Shypple': ('Digitale expediteur voor zeevracht', 'Ja', 'Enige in categorie', ''),
 'Port of Rotterdam': ('Havenbedrijf Rotterdam', 'Ja', 'Enige in categorie: Port of Amsterdam en North Sea Port toevoegen', ''),
 'Portbase': ('Digitaal platform voor de logistiek in Nederlandse havens', 'Ja', 'Enige in categorie', ''),
 'PostNL': ('Post en pakketten', 'Ja', 'Enige in categorie', ''),
 'Mammoet': ('Zwaar transport en hijswerk', 'Ja', 'Enige in categorie', ''),
 'Vopak': ('Tankopslag voor olie, chemie en gas', 'Ja', 'Enige in categorie', ''),
 'Vos Logistics': ('Wegtransport en logistiek in Europa', 'Ja', '', ''),
 'Den Hartogh': ('Logistiek voor vloeibare bulk: tankcontainers voor chemie en gassen', 'Nee', 'Categorie "logistiek voor vloeibare bulk en chemie"', 'https://www.denhartogh.com/services'),
 'Ewals Cargo Care': ('Intermodaal wegtransport in Europa', 'Ja', '', ''),
 'Wolters Kluwer': ('Vakinformatie en software voor juridisch, fiscaal, zorg en finance', 'Ja', '', ''),
 'Sdu': ('Juridische en fiscale vakinformatie', 'Ja', '', ''),
 'Boom uitgevers': ('Uitgever voor onderwijs, wetenschap en juridisch (Boom juridisch)', 'Deels', 'Alleen Boom juridisch meten, of categorie verbreden', ''),
 'Noordhoff': ('Lesmateriaal', 'Ja', '', ''),
 'Malmberg': ('Lesmateriaal', 'Ja', '', ''),
 'ThiemeMeulenhoff': ('Lesmateriaal', 'Ja', '', ''),
 'Vakmedianet': ('Vakbladen en vakinformatie', 'Ja', 'Enige in categorie', ''),
 'Elsevier': ('Wetenschappelijke informatie (onderdeel RELX)', 'Ja', '', ''),
 'Brill': ('Geesteswetenschappelijke uitgaven; sinds 2024 De Gruyter Brill (Berlijn)', 'Check', 'Afwegen of Brill als Nederlands bedrijf in de lijst blijft', 'https://www.degruyterbrill.com/publishing/about-us/news-insights/press-releases/brill-and-de-gruyter-to-create-leading-academic-publisher-in-the-humanities'),
 'IOS Press': ('Wetenschappelijke tijdschriften; sinds 2023 van Sage', 'Check', 'Afwegen of IOS Press als Nederlands bedrijf in de lijst blijft', 'https://www.sagepub.com/explore-our-content/press-office/press-releases/2023/11/02/sage-grows-research-portfolio-by-acquiring-ios-press'),
 'AFAS Software': ('ERP-, HR- en salarissoftware', 'Ja', '', ''),
 'Unit4': ('ERP- en HR-software voor middelgrote organisaties', 'Ja', '', ''),
 'Exact': ('Boekhoud- en bedrijfssoftware voor het mkb', 'Ja', '', ''),
 'SnelStart': ('Boekhoudsoftware voor het mkb', 'Ja', '', ''),
 'Moneybird': ('Boekhoudsoftware voor zzp en mkb', 'Ja', '', ''),
 'Bynder': ('Digital asset management', 'Ja', 'Enige in categorie', ''),
 'Mendix': ('Low-codeplatform (onderdeel Siemens)', 'Ja', 'Enige in categorie: Betty Blocks toevoegen', ''),
 'TOPdesk': ('Servicemanagementsoftware', 'Ja', 'Enige in categorie', ''),
 'Backbase': ('Software voor digitale bankdiensten', 'Ja', 'Enige in categorie', ''),
 'Planon': ('Software voor vastgoed- en facilitair beheer', 'Ja', 'Enige in categorie', ''),
 'Eurofiber': ('Glasvezelnetwerk voor bedrijven en overheden', 'Ja', '', ''),
 'Glaspoort': ('Aanleg van glasvezel in buitengebieden (KPN en APG), open netwerk, vooral huishoudens', 'Nee', 'Categorie "aanlegger van glasvezelnetwerken" (samen met Delta Fiber)', 'https://apg.nl/en/publication/apg-and-kpn-start-fiber-optics-company-glaspoort/'),
 'Delta Fiber': ('Glasvezel, vooral voor huishoudens', 'Deels', 'Categorie "aanlegger van glasvezelnetwerken" (samen met Glaspoort)', ''),
 'Voys': ('Zakelijke telefonie in de cloud', 'Ja', 'Enige in categorie: Speakup hierbij zetten', ''),
 'CM.com': ('Platform voor zakelijke berichten, betalingen en ticketing', 'Ja', '', ''),
 'Bird': ('Platform voor zakelijke berichten (voorheen MessageBird)', 'Ja', '', ''),
 'KPN': ('Telecom voor consument en zakelijk', 'Ja', '', ''),
 'VodafoneZiggo': ('Telecom voor consument en zakelijk', 'Ja', '', ''),
 'Odido': ('Telecom voor consument en zakelijk', 'Ja', '', ''),
 'Speakup': ('Zakelijke telefonie, vooral in de cloud', 'Deels', 'Naar categorie "zakelijke telefonie in de cloud" (bij Voys)', ''),
 'Xebia': ('IT-consultancy voor cloud, data, AI en software', 'Ja', '', ''),
 'ilionx': ('IT-consultancy voor cloud, data en digitale transformatie', 'Ja', '', ''),
 'Wortell': ('Microsoft-partner voor cloud, werkplek en security', 'Ja', '', ''),
 'Centric': ('IT-diensten (software, cloud, security, data) en 200+ softwareoplossingen voor retail, logistiek, finance en overheid', 'Deels', 'Categorie "IT-dienstverlener en softwareleverancier voor overheid en bedrijven". Naam wordt streng geteld (strict): controleren op de opgeslagen antwoorden', 'https://www.centric.eu/lt/who-we-are/'),
 'Conclusion': ('Groep van IT- en adviesbedrijven', 'Deels', 'Categorie breder ("IT-dienstverlener"); naam wordt streng geteld (strict)', ''),
 'Info Support': ('Maatwerksoftware, consultancy en opleidingen', 'Ja', '', ''),
 'Eye Security': ('Cybersecurity voor het mkb', 'Ja', '', ''),
 'Northwave': ('Cybersecurity en managed security', 'Ja', '', ''),
 'Schuberg Philis': ('Beheer van bedrijfskritische IT', 'Ja', '', ''),
 'Sue': ('IT-infrastructuur en managed services', 'Ja', 'Naam wordt streng geteld (strict)', ''),
 'Nebius': ('GPU-cloud voor AI', 'Ja', 'Enige in categorie', ''),
 'Leaseweb': ('Dedicated servers en cloudhosting', 'Ja', '', ''),
 'Previder': ('Cloudhosting en datacenterdiensten', 'Ja', '', ''),
 'NorthC': ('Datacenters voor colocatie', 'Ja', 'Enige in categorie', ''),
 'AMS-IX': ('Internetknooppunt', 'Ja', 'Enige in categorie: NL-ix toevoegen', ''),
 'TransIP': ('Webhosting en domeinnamen', 'Ja', '', ''),
 'Hostnet': ('Webhosting en domeinnamen', 'Ja', '', ''),
 'Antagonist': ('Webhosting en domeinnamen', 'Ja', '', ''),
 'Vimexx': ('Webhosting en domeinnamen', 'Ja', '', ''),
 'Mijndomein': ('Webhosting, domeinnamen en websitebouwer', 'Ja', '', ''),
 'Adyen': ('Betaalplatform voor grote bedrijven en webwinkels', 'Ja', '', ''),
 'Mollie': ('Betaalprovider voor webwinkels en mkb', 'Ja', '', ''),
 'MultiSafepay': ('Betaalprovider voor webwinkels', 'Ja', '', ''),
 'Buckaroo': ('Betaalprovider voor webwinkels en bedrijven', 'Ja', '', ''),
 'ING': ('Bank voor particulieren en bedrijven', 'Ja', '', ''),
 'ABN AMRO': ('Bank voor particulieren en bedrijven', 'Ja', '', ''),
 'Rabobank': ('Bank voor particulieren, mkb en agri', 'Ja', '', ''),
 'Triodos Bank': ('Duurzame bank voor particulieren en bedrijven', 'Ja', '', ''),
 'NIBC': ('Bank; focus is de laatste jaren verschoven naar hypotheken', 'Check', 'Nagaan of "zakelijke bank" nog klopt', ''),
 'Knab': ('Online bank voor ondernemers (onderdeel BAWAG)', 'Ja', '', ''),
 'Atradius': ('Kredietverzekering', 'Ja', 'Enige in categorie', ''),
 'DAS': ('Rechtsbijstandsverzekering', 'Ja', 'Enige in categorie: ARAG toevoegen', ''),
 'Achmea': ('Verzekeringsgroep (Centraal Beheer, Interpolis, Zilveren Kruis)', 'Ja', '', ''),
 'NN Group': ('Verzekeraar en pensioenen', 'Ja', '', ''),
 'a.s.r.': ('Verzekeraar en pensioenen', 'Ja', '', ''),
 'De Goudse': ('Verzekeraar voor mkb, via adviseurs', 'Ja', '', ''),
 'Univé': ('Coöperatieve verzekeraar, vooral particulieren en agrarisch', 'Deels', 'Laten staan of categorie verbreden', ''),
 'Klaverblad': ('Verzekeraar via adviseurs', 'Ja', '', ''),
 'Bovemij': ('Verzekeraar voor de mobiliteitsbranche', 'Deels', 'Categorie "verzekeraar voor de mobiliteitsbranche" of laten staan', ''),
 'Nh1816': ('Verzekeraar via adviseurs, particulier en zakelijk', 'Ja', '', ''),
 'De Brauw Blackstone Westbroek': ('Advocatenkantoor voor ondernemingsrecht', 'Ja', '', ''),
 'NautaDutilh': ('Advocatenkantoor voor ondernemingsrecht', 'Ja', '', ''),
 'Loyens & Loeff': ('Advocaten en belastingadviseurs', 'Ja', '', ''),
 'Houthoff': ('Advocatenkantoor voor ondernemingsrecht', 'Ja', '', ''),
 'Stibbe': ('Advocatenkantoor voor ondernemingsrecht', 'Ja', '', ''),
 'AKD': ('Advocatenkantoor voor bedrijven', 'Ja', '', ''),
 'Van Doorne': ('Advocatenkantoor voor bedrijven', 'Ja', '', ''),
 'Pels Rijcken': ('Landsadvocaat; vooral overheid, gemeenten, zorg en onderwijs, ook bedrijven', 'Deels', 'Categorie "advocatenkantoor voor overheid en bestuursrecht"', 'https://pelsrijcken.nl/en/about-us'),
 'Lexence': ('Advocatenkantoor voor bedrijven', 'Ja', '', ''),
 'Kennedy Van der Laan': ('Advocatenkantoor voor bedrijven', 'Ja', '', ''),
 'Berenschot': ('Organisatieadvies, onder meer voor overheid en zorg', 'Ja', '', ''),
 'Twynstra Gudde': ('Organisatie- en projectadvies', 'Ja', '', ''),
 'KplusV': ('Advies voor overheid en organisaties', 'Ja', '', ''),
 'Highberg': ('Organisatie- en strategieadvies', 'Ja', '', ''),
 'Boer & Croon': ('Strategie, interim en transformatie', 'Ja', '', ''),
 'AEF': ('Advies voor de publieke sector', 'Deels', 'Categorie "adviesbureau voor de publieke sector" (met PBLQ)', 'https://www.consultancy.nl/rankings/2024/beste-adviesbureaus-per-sector-2024/overheid'),
 'Ebbinge': ('Organisatieadvies', 'Ja', '', ''),
 'Rebel Group': ('Advies over infrastructuur, financiering en publiek-private projecten', 'Deels', 'Categorie "adviesbureau voor infrastructuur en financiering"', ''),
 'Gupta Strategists': ('Strategieadvies voor de zorg', 'Deels', 'Categorie "adviesbureau voor de zorg"', 'https://www.consultancy.nl/rankings/2025/beste-adviesbureaus-van-nederland-per-sector-2025/zorg'),
 'PBLQ': ('Advies voor de overheid', 'Deels', 'Categorie "adviesbureau voor de publieke sector" (met AEF)', 'https://www.consultancy.nl/rankings/2024/beste-adviesbureaus-per-sector-2024/overheid'),
 'Arcadis': ('Ingenieurs- en adviesbureau', 'Ja', '', ''),
 'Royal HaskoningDHV': ('Ingenieurs- en adviesbureau', 'Ja', '', ''),
 'Witteveen+Bos': ('Ingenieurs- en adviesbureau', 'Ja', '', ''),
 'Antea Group': ('Ingenieurs- en adviesbureau', 'Ja', '', ''),
 'Tauw': ('Ingenieursbureau voor milieu en water', 'Ja', '', ''),
 'Movares': ('Ingenieursbureau voor mobiliteit en spoor', 'Ja', '', ''),
 'Deerns': ('Ingenieursbureau voor installaties in gebouwen', 'Ja', '', ''),
 'Kiwa': ('Keuren, testen en certificeren', 'Ja', '', ''),
 'Normec': ('Keuren, testen en certificeren', 'Ja', '', ''),
 'Fugro': ('Geodata en bodemonderzoek', 'Ja', 'Enige in categorie', ''),
 'DEPT': ('Digitaal bureau voor marketing en technologie', 'Ja', '', ''),
 'iO': ('Digitaal bureau voor marketing en technologie', 'Ja', '', ''),
 'Fabrique': ('Digitaal ontwerpbureau', 'Ja', '', ''),
 'Motivaction': ('Marktonderzoek', 'Ja', '', ''),
 'Blauw Research': ('Marktonderzoek', 'Ja', '', ''),
 'Integron': ('Klantervaringsonderzoek', 'Ja', '', ''),
 'Markteffect': ('Marktonderzoek', 'Ja', '', ''),
 'MarketResponse': ('Marktonderzoek en data voor marketing', 'Ja', '', ''),
 'Ster': ('Verkoop van reclame bij de publieke omroep', 'Ja', '', ''),
 'Ad Alliance': ('Verkoop van reclame op tv en online', 'Ja', '', ''),
 'Brunel': ('Detachering van specialisten', 'Ja', '', ''),
 'Calco': ('Traineeships en detachering in IT en data', 'Ja', '', ''),
 'Maandag': ('Detachering van professionals', 'Ja', '', ''),
 'Randstad': ('Uitzenden en werving', 'Ja', '', ''),
 'YoungCapital': ('Uitzenden en werving, vooral jongeren', 'Ja', '', ''),
 'Olympia': ('Uitzendbureau', 'Ja', '', ''),
 'OTTO Work Force': ('Uitzendbureau voor arbeidsmigranten', 'Ja', '', ''),
 'Start People': ('Uitzendbureau', 'Ja', '', ''),
 'Timing': ('Uitzendbureau', 'Ja', '', ''),
 'Unique': ('Uitzendbureau', 'Ja', '', ''),
}
for n in ('Boskalis', 'Van Oord'):
    NL[n] = ('Baggerwerk en waterbouw', 'Ja', '', '')
for n in ('BAM', 'Heijmans', 'VolkerWessels', 'Dura Vermeer', 'Strukton', 'Ballast Nedam'):
    NL[n] = ('Bouw en infrastructuur', 'Ja', '', '')
for n in ('Allseas', 'Heerema Marine Contractors'):
    NL[n] = ('Offshore installaties en pijpleidingen', 'Ja', '', '')
for n, t in (('IMCD', 'Distributie van specialty chemicals'), ('Caldic', 'Distributie van ingrediënten en chemie'),
             ('Sligro', 'Groothandel voor horeca en foodservice'), ('Hanos', 'Groothandel voor horeca'),
             ('Technische Unie', 'Groothandel voor installateurs'), ('Wasco', 'Groothandel voor installateurs'),
             ('Rensa', 'Groothandel voor installateurs'), ('ERIKS', 'Industriële componenten en diensten')):
    NL[n] = (t, 'Ja', '', '')

EN = {
 'RWE': ('Stroomopwekking en energiehandel; levert via PPA\'s aan grote bedrijven', 'Deels', 'Categorie "producent van duurzame stroom en PPA\'s voor bedrijven" (met Statkraft en Ørsted)', 'https://www.rwe.com/en/the-group/rwest/energy-solutions'),
 'Statkraft': ('Duurzame opwekking en PPA\'s voor bedrijven', 'Deels', 'Zelfde nieuwe categorie als RWE en Ørsted', 'https://statkraft.com/what-we-offer'),
 'Ørsted': ('Ontwikkelaar van windparken op zee', 'Deels', 'Enige in categorie: samen met RWE en Statkraft in een nieuwe categorie', ''),
 'monday.com': ('Werk- en projectmanagementplatform voor alle teams', 'Deels', 'Categorie "work management and project management software"; Atlassian blijft bij issue tracking', 'https://zapier.com/blog/what-is-monday-com/'),
 'Workday': ('Cloudsoftware voor HR en finance', 'Ja', '', ''),
 'ServiceNow': ('Platform voor IT- en servicemanagement', 'Ja', 'Enige in categorie: concurrent toevoegen of samenvoegen', ''),
 'Microsoft': ('Breed softwarebedrijf; hier gemeten op Dynamics 365 CRM', 'Check', 'Meting: elke vermelding van Microsoft telt mee. Alleen "Dynamics 365" laten tellen', ''),
 'Klarna': ('Achteraf betalen en betaalmethoden voor webwinkels', 'Deels', 'Laten staan of categorie "achteraf betalen"', ''),
 'Kongsberg': ('Maritieme technologie en defensie', 'Ja', '', ''),
 'Ferrovial': ('Concessies voor wegen en luchthavens, plus bouw', 'Deels', 'Laten staan; vermelden dat concessies groter zijn dan bouw', ''),
 'Bunzl': ('Distributie van verbruiksartikelen voor bedrijven', 'Ja', 'Enige in categorie', ''),
 'Flexport': ('Digitale expediteur', 'Ja', 'Enige in categorie: samenvoegen met de expediteurs', ''),
 'Informa': ('Beurzen, B2B-events en vakinformatie', 'Ja', 'Enige in categorie: RX toevoegen of samenvoegen', ''),
}
CAT_NL = {
 'chemical company for industrial customers': 'Chemie voor industriële klanten', 'specialty chemicals supplier': 'Specialty chemicals',
 'electrical equipment and automation supplier': 'Elektrotechniek en automatisering voor industrie en gebouwen',
 'semiconductor manufacturer for automotive and industrial applications': 'Chips voor auto en industrie',
 'construction and mining equipment manufacturer': 'Bouw- en mijnbouwmachines', 'industrial compressor supplier': 'Industriële compressoren',
 'semiconductor equipment supplier': 'Apparatuur voor chipfabrieken', 'commercial aircraft manufacturer': 'Verkeersvliegtuigen',
 'marine engine and ship technology supplier': 'Scheepsmotoren en maritieme technologie', 'truck manufacturer': 'Vrachtwagens',
 'energy supplier for businesses': 'Energieleverancier, ook voor bedrijven', 'dredging and marine construction contractor': 'Baggerwerk en waterbouw',
 'infrastructure construction contractor': 'Bouw en infrastructuur', 'chemical distributor': 'Distributie van chemie',
 'distributor of business consumables': 'Verbruiksartikelen voor bedrijven', 'electrical supplies wholesaler': 'Groothandel in elektrotechniek',
 'industrial supplies distributor': 'Groothandel in industriële benodigdheden', 'container shipping company': 'Containerrederij',
 'digital freight forwarder': 'Digitale expediteur', 'freight forwarder and logistics provider': 'Expediteur en logistiek',
 'parcel and express delivery company': 'Pakketten en expres', 'B2B events and information company': 'Beurzen en vakinformatie',
 'financial data and analytics provider': 'Financiële data en analyses', 'legal and tax information provider': 'Juridische en fiscale informatie',
 'research and advisory company': 'Onderzoek en advies (analistenbureau)', 'scientific publisher': 'Wetenschappelijke uitgeverij',
 'CRM software for B2B companies': 'CRM-software', 'ERP software for enterprises': 'ERP-software voor grote bedrijven',
 'IT service management platform': 'IT-servicemanagement', 'issue tracking and project management for software teams': 'Issue tracking en projectmanagement voor softwareteams',
 'business fiber network provider': 'Glasvezelnetwerk voor bedrijven', 'business telecom provider': 'Telecom voor bedrijven',
 'communications platform for business messaging': 'Platform voor zakelijke berichten', 'IT consulting and services firm': 'IT-consultancy en IT-diensten',
 'CDN and web security platform': 'CDN en websitebeveiliging', 'cloud hosting provider for developers': 'Cloudhosting voor developers',
 'data center colocation provider': 'Datacenters voor colocatie', 'corporate bank': 'Zakelijke bank', 'payment provider for online businesses': 'Betaalprovider voor webwinkels',
 'business insurance provider': 'Verzekeraar voor bedrijven', 'reinsurance company': 'Herverzekeraar', 'trade credit insurer': 'Kredietverzekeraar',
 'international law firm for corporate law': 'Internationaal advocatenkantoor voor ondernemingsrecht', 'audit and consulting firm': 'Accountancy en advies',
 'strategy consulting firm': 'Strategieadvies', 'engineering consultancy': 'Ingenieursadvies', 'testing, inspection and certification company': 'Testen, keuren en certificeren',
 'advertising agency network': 'Reclamenetwerk', 'market research company': 'Marktonderzoek', 'executive search firm': 'Executive search',
 'staffing and recruitment agency': 'Uitzenden en werving', 'offshore wind energy developer': 'Windparken op zee',
}
EN_DEFAULT = {
 'c20': 'Chemie voor industriële klanten', 'c26': 'Elektrotechniek, automatisering of chips', 'c28': 'Machines en industriële apparatuur',
 'c29': 'Vliegtuigen, trucks of maritieme technologie', 'c35': 'Energieleverancier', 'c42': 'Bouw en infrastructuur', 'c46': 'Groothandel en distributie',
 'c49': 'Vervoer en logistiek', 'c581': 'Informatie, data en uitgeverij', 'c582': 'Bedrijfssoftware', 'c61': 'Telecom', 'c62': 'IT-diensten',
 'c63': 'Hosting, CDN of datacenters', 'c64': 'Bank of betaalprovider', 'c65': 'Verzekeraar', 'c69': 'Internationaal advocatenkantoor',
 'c70': 'Advies en accountancy', 'c71': 'Ingenieursadvies of testen en keuren', 'c73': 'Reclame of marktonderzoek', 'c78': 'Werving en selectie',
}

def rows():
    out = []
    for L, info in (('nl', NL), ('intl', EN)):
        cnt = collections.Counter(c['cat'] for c in COMP[L])
        for c in sorted(COMP[L], key=lambda c: (c['sector'], c['cat'], c['name'])):
            sec = COMP['sectors'][c['sector']][0 if L == 'nl' else 1]
            d = info.get(c['name'])
            if not d:
                if L == 'nl':
                    raise SystemExit('geen beschrijving: ' + c['name'])
                d = (CAT_NL[c['cat']], 'Ja', '', '')
            doet, oordeel, voorstel, bron = d
            out.append({
                'Lijst': 'Nederland' if L == 'nl' else 'Internationaal',
                'Sector': sec, 'Bedrijf': c['name'], 'Domein': c['domain'], 'Categorie nu': c['cat'],
                'Wat het bedrijf doet': doet, 'Klopt de categorie': oordeel,
                'Enige in categorie': 'ja' if cnt[c['cat']] == 1 else '',
                'Streng geteld': 'ja' if c.get('strict') else '',
                'Voorstel januari': voorstel, 'Bron': bron,
            })
    return out

if __name__ == '__main__':
    r = rows()
    order = {'Nee': 0, 'Check': 1, 'Deels': 2, 'Ja': 3}
    r.sort(key=lambda x: (order[x['Klopt de categorie']], x['Enige in categorie'] != 'ja', x['Lijst'] != 'Nederland', x['Sector'], x['Bedrijf']))
    cols = ['Bedrijf', 'Klopt de categorie', 'Categorie nu', 'Wat het bedrijf doet', 'Voorstel januari', 'Sector', 'Lijst',
            'Enige in categorie', 'Streng geteld', 'Domein', 'Bron']
    r = [{k: x[k] for k in cols} for x in r]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit-2026-12.csv')
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(r[0].keys())); w.writeheader(); w.writerows(r)
    c = collections.Counter((x['Lijst'], x['Klopt de categorie']) for x in r)
    print(len(r), 'rijen', dict(c))
    print('enige in categorie:', collections.Counter(x['Lijst'] for x in r if x['Enige in categorie']))
