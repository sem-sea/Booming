# -*- coding: utf-8 -*-
"""Groeistrategiegids / Growth Strategy Guide, UNIFY Framework 2.0 (NL and EN).
Builds one HTML file per language with fixed A4 pages; render.js prints them to PDF."""
import html, sys

FONTS = '../../../wp-content/themes/booming-venture/assets/fonts/'
IMG = 'img/'

def build(lang):
    nl = lang == 'nl'
    def t(a, b):
        return a if nl else b
    e = html.escape
    U = {
        'check': t('boomingventure.com/nl/ai-check', 'boomingventure.com/ai-visibility-check'),
        'index': t('boomingventure.com/nl/b2b-geo-index', 'boomingventure.com/b2b-geo-index'),
        'qs': t('boomingventure.com/nl/boardroom-quickscan', 'boomingventure.com/boardroom-quickscan'),
        'funnel': t('boomingventure.com/nl/funnel-calculator', 'boomingventure.com/funnel-calculator'),
        'roi': t('boomingventure.com/nl/roi-forecaster', 'boomingventure.com/roi-forecaster'),
        'geo': t('boomingventure.com/nl/diensten/geo', 'boomingventure.com/services/geo'),
    }
    GUIDE = t('Groeistrategiegids 2.0', 'Growth Strategy Guide 2.0')
    pages = []
    n = [0]

    def page(body, cls='', foot=True):
        n[0] += 1
        f = (f'<footer><span>boomingventure.com</span><span>{GUIDE}</span><span class="pn">{n[0]:02d}</span></footer>' if foot else '')
        pages.append(f'<section class="page {cls}">{body}{f}</section>')

    def head(kicker, title, sub=''):
        return (f'<header class="ch"><i class="rule"></i><div class="kick">{kicker}</div><h1>{title}</h1>'
                + (f'<p class="sub">{sub}</p>' if sub else '') + '</header>')

    def ul(items, cls='dots'):
        return f'<ul class="{cls}">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

    def boxes(items):
        return '<ul class="boxes">' + ''.join(f'<li><i></i><span>{x}</span></li>' for x in items) + '</ul>'

    def src(text):
        return f'<p class="src">{text}</p>'

    # ------------------------------------------------------------------ 1 cover
    page(f'''
    <div class="cover-text">
      <div class="kick">{t('Groeistrategiegids · UNIFY Framework 2.0', 'Growth Strategy Guide · UNIFY Framework 2.0')}</div>
      <h1 class="cover-h">{t('Groei als B2B-bedrijf met één systeem. Gevonden in Google en in AI.', 'Grow your B2B company with one system. Found in Google and in AI.')}</h1>
      <i class="rule wide"></i>
      <p class="cover-sub"><b>{t('Van losse acties naar één groeimotor', 'From loose actions to one growth engine')}</b><br>
      {t('Met de frameworks, checklists en templates die we in klantwerk gebruiken. Nu met GEO: zo noemen ChatGPT, Claude, Gemini en Perplexity jouw bedrijf.',
         'With the frameworks, checklists and templates we use in client work. Now with GEO: how ChatGPT, Claude, Gemini and Perplexity come to name your company.')}</p>
      <div class="cover-meta">{t('Versie 2.0 · december 2026', 'Version 2.0 · December 2026')}</div>
    </div>
    <div class="mosaic">
      <div class="m p" style="grid-area:1/4;background-image:url({IMG}team-notes.jpg)"></div>
      <div class="m teal" style="grid-area:2/3"></div><div class="m tri" style="grid-area:2/4"></div>
      <div class="m p" style="grid-area:3/2;background-image:url({IMG}team-teal.jpg)"></div>
      <div class="m navy" style="grid-area:3/3"></div><div class="m p" style="grid-area:3/4;background-image:url({IMG}duo-women.jpg)"></div>
      <div class="m p" style="grid-area:4/1;background-image:url({IMG}duo-men.jpg)"></div><div class="m teal" style="grid-area:4/2"></div>
      <div class="m tri2" style="grid-area:4/3"></div>
      <div class="m logo" style="grid-area:4/4"><span>Booming<br>Venture</span></div>
    </div>
    ''', 'cover', foot=False)

    # ------------------------------------------------------------------ 2 about + contents
    toc = [
        ('', t('Inleiding', 'Introduction'), t('Waarom een systeem het wint van losse acties', 'Why a system beats loose actions')),
        ('01', t('Wat UNIFY is', 'What UNIFY is'), t('Vijf fasen voor één groeimotor, met GEO in elke fase.', 'Five phases for one growth engine, with GEO in every phase.')),
        ('02', t('GEO: gevonden worden in AI', 'GEO: getting found in AI'), t('Wat AI-assistenten gebruiken en hoe je erin komt. Met cijfers uit de B2B GEO Index.', 'What AI assistants use and how you get in. With figures from the B2B GEO Index.')),
        ('03', t('Overzicht in beeld', 'The overview in pictures'), t('Vier dashboards: vliegwiel, funnelheatmap, triggerkaart en personapaden.', 'Four dashboards: flywheel, funnel heatmap, trigger map and persona paths.')),
        ('04', t('De uitvoering', 'Execution'), t('Van prompts tot CRM-logica, plus een plan voor 30 dagen.', 'From prompts to CRM logic, plus a 30-day plan.')),
        ('05', t('Diagnose en verbeteren', 'Diagnose and improve'), t('De 25-puntencheck: vind wat je groei remt.', 'The 25-point check: find what slows your growth.')),
        ('06', t('Distributie', 'Distribution'), t('Content, gesprekken en vermeldingen die klanten opleveren.', 'Content, conversations and mentions that win clients.')),
        ('07', t('Behouden en laten groeien', 'Retain and compound'), t('Elke klant meer waard maken, met minder moeite.', 'Make every client worth more, with less effort.')),
        ('', t('Checklist, ROI-rekenhulp en contact', 'Checklist, ROI calculator and contact'), t('Direct aan de slag.', 'Get started today.')),
    ]
    toc_html = ''.join(f'<div class="toc-i"><b>{k or "+"}</b><div><h3>{a}</h3><p>{d}</p></div></div>' for k, a, d in toc)
    page(f'''
    <div class="about">
      <div class="about-img" style="background-image:url({IMG}team-board.jpg)"></div>
      <div class="about-txt"><h2>{t('Over Booming Venture', 'About Booming Venture')}</h2>
      <p><b>{t('Booming Venture uit Rotterdam helpt B2B-bedrijven aan meer klanten uit Google, LinkedIn en AI-antwoordmachines zoals ChatGPT en Perplexity.',
               'Booming Venture, based in Rotterdam, helps B2B companies win more clients from Google, LinkedIn and AI answer engines like ChatGPT and Perplexity.')}</b>
      {t('Strategie, uitvoering en meting in één team. Elke maand meten we in de B2B GEO Index hoe zichtbaar 400 B2B-bedrijven zijn in AI.',
         'Strategy, execution and measurement in one team. Every month we measure in the B2B GEO Index how visible 400 B2B companies are in AI.')}</p></div>
    </div>
    <h2 class="toc-h">{t('Inhoud', 'Contents')}</h2>
    <div class="toc">{toc_html}</div>
    ''')

    # ------------------------------------------------------------------ 3 divider
    page(f'''<div class="divider" style="background-image:url({IMG}woman-tablet.jpg)"><div class="veil"></div>
      <i class="vrule top"></i><p>{t('Verbind strategie, tools en teams tot <b>één groeimotor</b>.', 'Connect strategy, tools and teams into <b>one growth engine</b>.')}</p><i class="vrule bot"></i></div>''', 'full', foot=False)

    # ------------------------------------------------------------------ 4 introduction
    page(head(t('Inleiding', 'Introduction'), t('Waarom een systeem het wint van losse acties', 'Why a system beats loose actions')) + f'''
    <div class="cols">
      <div>
        <p class="lead">{t('Kopen gaat anders dan een paar jaar geleden. Volgens Forrester gebruikt 94% van de zakelijke kopers AI tijdens het inkoopproces. Ze vragen ChatGPT, Claude, Gemini of Perplexity welke leveranciers passen, vaak nog voordat ze een website bezoeken of sales spreken.',
                              'Buying works differently than a few years ago. According to Forrester, 94% of business buyers use AI during their buying process. They ask ChatGPT, Claude, Gemini or Perplexity which suppliers fit, often before they visit a website or talk to sales.')}</p>
        <p>{t('Toch werken veel marketingteams nog van campagne naar campagne. Dat geeft bekende problemen:', 'Yet many marketing teams still work from campaign to campaign. That leads to familiar problems:')}</p>
        {ul([t('Een verhaal dat per kanaal anders klinkt', 'A story that sounds different in every channel'),
             t('Tools die niet met elkaar praten', 'Tools that do not talk to each other'),
             t('Veel werk, maar onduidelijk wat het oplevert', 'Lots of work, but unclear what it brings in'),
             t('Meer AI, maar minder samenhang', 'More AI, but less coherence'),
             t('En nieuw: AI noemt je concurrenten, en jou niet', 'And new: AI names your competitors, but not you')])}
        <p class="punch">{t('Het team werkt harder, maar groeit langzamer.', 'The team works harder, but grows slower.')}</p>
      </div>
      <div>
        <h3>{t('Van campagnes naar een systeem', 'From campaigns to a system')}</h3>
        <p>{t('Campagnes zijn kort. Een systeem blijft. UNIFY verbindt strategie met uitvoering, zodat elke actie de volgende sterker maakt.', 'Campaigns are short. A system stays. UNIFY connects strategy to execution, so every action makes the next one stronger.')}</p>
        <p>{t('Het helpt je:', 'It helps you:')}</p>
        {ul([t('Van gokken naar overzicht', 'Move from guesswork to clarity'),
             t('Van losse delen naar één flow', 'Turn loose parts into one flow'),
             t('Gevonden worden waar kopers zoeken: in Google en in AI', 'Get found where buyers search: in Google and in AI'),
             t('Groeien zonder steeds meer mensen', 'Grow without adding more and more people')])}
        <div class="note"><h4>{t('Nieuw in versie 2.0', 'New in version 2.0')}</h4>
        <p>{t('GEO in elke fase, cijfers uit de B2B GEO Index, een 25-puntencheck met AI-zichtbaarheid en een ROI-rekenhulp.', 'GEO in every phase, figures from the B2B GEO Index, a 25-point check that includes AI visibility, and an ROI calculator.')}</p></div>
      </div>
    </div>
    <div class="band" style="background-image:url({IMG}team-lamps.jpg)"></div>
    ''' + src(t('Bron: Forrester, The State of Business Buying 2026.', 'Source: Forrester, The State of Business Buying 2026.')))

    # ------------------------------------------------------------------ 5 chapter 1
    phases = [
        ('U', t('Begrijpen', 'Understand'), 'c1',
         t('Weet wat kopers zoeken en waar ze afhaken.', 'Know what buyers look for and where they drop off.'),
         t('Verzamel signalen uit CRM, salesgesprekken en reviews op één plek. Laat sales en klantenservice elke maand meekijken.', 'Collect signals from CRM, sales calls and reviews in one place. Have sales and customer service review them every month.'),
         t('Stel de vragen die kopers aan AI stellen. Wie wordt er genoemd?', 'Ask the questions buyers ask AI. Who gets named?')),
        ('N', t('Begeleiden', 'Nurture'), 'c2',
         t('Geef elke lead de juiste inhoud op het juiste moment.', 'Give every lead the right content at the right moment.'),
         t('Gebruik tags en automatisering in je CRM om per fase en rol te mailen. Regel vooraf met legal hoe je met data omgaat.', 'Use tags and automation in your CRM to email by stage and role. Agree with legal up front how you handle data.'),
         t('Schrijf pagina\'s die direct antwoord geven, zodat AI ze kan citeren.', 'Write pages that answer directly, so AI can quote them.')),
        ('I', t('Verbinden', 'Integrate'), 'c3',
         t('Laat CRM, e-mail, ads, AI en Slack samenwerken.', 'Make CRM, email, ads, AI and Slack work together.'),
         t('Automatiseer leadflows met Make, Zapier of HubSpot. Betrek IT vroeg. Stel leadscoring en een seintje naar sales in.', 'Automate lead flows with Make, Zapier or HubSpot. Involve IT early. Set up lead scoring and an alert to sales.'),
         t('Laat AI-crawlers je site lezen en meet AI-verkeer apart in GA4.', 'Let AI crawlers read your site and measure AI traffic separately in GA4.')),
        ('F', t('Voorspellen', 'Forecast'), 'c4',
         t('Reken ROI, CAC en LTV uit voordat je start.', 'Work out ROI, CAC and LTV before you start.'),
         t('Maak per kanaal een simpel ROI-model. Stem af met finance. Laat AI scenario\'s doorrekenen.', 'Build a simple ROI model per channel. Align with finance. Let AI run the scenarios.'),
         t('Neem AI-zichtbaarheid op als KPI, naast leads en omzet.', 'Add AI visibility as a KPI, next to leads and revenue.')),
        ('Y', t('Opleveren', 'Yield'), 'c5',
         t('Start, test en leer van elke ronde.', 'Launch, test and learn from every round.'),
         t('Werk in sprints van 30 dagen. Zet de belangrijkste cijfers in één dashboard dat sales en klantenservice ook zien.', 'Work in 30-day sprints. Put the key numbers in one dashboard that sales and customer service can see too.'),
         t('Meet elke maand opnieuw: noemt AI je vaker dan vorige maand?', 'Measure again every month: does AI name you more often than last month?')),
    ]
    rows = ''.join(f'''<div class="ph"><div class="ph-l {c}"><b>{L}</b><span>{name}</span></div>
      <div class="ph-r"><p class="ph-what">{what}</p><p><b>{t('Zo doe je het:', 'How:')}</b> {how}</p><p class="ph-geo"><b>GEO:</b> {geo}</p></div></div>''' for L, name, c, what, how, geo in phases)
    page(head(t('Hoofdstuk 01', 'Chapter 01'), t('Wat UNIFY is', 'What UNIFY is'), t('De vijf fasen van het UNIFY Framework: Understand, Nurture, Integrate, Forecast, Yield.', 'The five phases of the UNIFY Framework: Understand, Nurture, Integrate, Forecast, Yield.'))
         + f'<div class="phases">{rows}</div>' + f'''
    <div class="why"><h4>{t('Waarom het werkt', 'Why it works')}</h4>
    <p>{t('UNIFY is gemaakt voor B2B-bedrijven waar marketing, sales, IT, finance en legal samen moeten werken. Het helpt je:', 'UNIFY is built for B2B companies where marketing, sales, IT, finance and legal need to work together. It helps you:')}</p>
    {ul([t('Groeien zonder extra mensen', 'Grow without extra headcount'), t('Strategie en uitvoering verbinden', 'Connect strategy to execution'),
         t('Uitgaven onderbouwen met echte cijfers', 'Justify spend with real numbers'), t('Kortere salescycli door betere samenwerking', 'Shorten sales cycles through better collaboration'),
         t('Sales, IT en legal op één lijn, zonder vertraging', 'Keep sales, IT and legal aligned, without slowdowns')], 'dots two')}</div>''')

    # ------------------------------------------------------------------ 6 chapter 2: GEO
    page(head(t('Hoofdstuk 02', 'Chapter 02'), t('GEO: gevonden worden in AI', 'GEO: getting found in AI')) + f'''
    <p class="capsule">{t('GEO (Generative Engine Optimization) is het verbeteren van je website en je aanwezigheid op andere sites, zodat AI-assistenten zoals ChatGPT, Claude, Gemini en Perplexity jouw bedrijf noemen en citeren.',
                         'GEO (Generative Engine Optimization) means improving your website and your presence on other sites, so AI assistants like ChatGPT, Claude, Gemini and Perplexity name and cite your company.')}</p>
    <p>{t('Elke maand stellen we deze vier assistenten koopvragen over 400 B2B-bedrijven in 20 sectoren, zoals een inkoper dat doet. Dit zagen we in de eerste editie:',
          'Every month we ask these four assistants buyer questions about 400 B2B companies in 20 sectors, the way a buyer would. This is what we saw in the first edition:')}</p>
    <div class="stats">
      <div class="stat"><b>74% <small>{t('tegen', 'vs')}</small> 7%</b><p>{t('van de genoemde indexbedrijven is Nederlands bij een Nederlandse koopvraag. In het Engels: 7%. Taal telt.', 'of the index companies AI names are Dutch when the buyer question is in Dutch. In English: 7%. Language matters.')}</p></div>
      <div class="stat"><b>0,17</b><p>{t('samenhang tussen websitescore en AI-score: zwak. Een goede website alleen is niet genoeg.', 'correlation between website score and AI score: weak. A good website alone is not enough.')}</p></div>
      <div class="stat"><b>42</b><p>{t('Nederlandse bedrijven hebben een sterke website en worden toch weinig genoemd.', 'Dutch companies have a strong website and are still rarely named.')}</p></div>
      <div class="stat"><b>58%</b><p>{t('van de genoemde bedrijven hebben twee assistenten gemiddeld gemeen. Elke assistent geeft een ander lijstje.', 'of named companies are shared by two assistants, on average. Each assistant gives a different list.')}</p></div>
    </div>
    <h3>{t('Waar AI zijn antwoord vandaan haalt', 'Where AI gets its answer')}</h3>
    <p>{t('AI leunt op gidsen, vergelijkers en vakmedia. Wie daar goed beschreven staat, wordt vaker genoemd. Meest aangehaalde bron per sector, als deel van de antwoorden:',
          'AI leans on directories, comparison sites and trade media. Companies described well there get named more often. Most cited source per sector, as a share of the answers:')}</p>
    <div class="bars">
      {''.join(f'<div class="bar"><span class="bl">{a}</span><span class="bh">{h}</span><span class="bt"><i style="width:{p}%"></i></span><b>{p}%</b></div>' for a, h, p in [
        (t('Managementadvies', 'Management consulting (NL)'), 'consultancy.nl', 67), (t('Juridische dienstverlening', 'Legal services (NL)'), 'juristenblog.nl', 50),
        (t('Chemie', 'Chemicals (NL)'), 'europages.nl', 38), (t('Software', 'Software (NL)'), 'bedrijfssoftwaregids.nl', 24)])}
    </div>
    <div class="note two-c"><div><h4>{t('Uit de index', 'From the index')}</h4>
      <p>{t('Centric heeft een websitescore van 98, maar werd in geen van de 12 AI-antwoorden genoemd. CM.com combineert een websitescore van 100 met een vermelding in elk antwoord: nummer 1 van 200 Nederlandse bedrijven.',
            'Centric has a website score of 98, but was named in none of the 12 AI answers. CM.com combines a website score of 100 with a mention in every answer: number 1 of 200 Dutch companies.')}</p></div>
      <div><h4>{t('Wat dit betekent', 'What it means')}</h4><p>{t('Werk aan twee kanten: een site die AI goed kan lezen, en vermeldingen op de plekken die AI gebruikt.', 'Work on two fronts: a site AI can read well, and mentions in the places AI uses.')}</p></div></div>
    ''' + src(t('Bron: B2B GEO Index, meting van 1 december 2026: 1.727 antwoorden van ChatGPT, Claude, Gemini en Perplexity. ' + U['index'],
                'Source: B2B GEO Index, measurement of 1 December 2026: 1,727 answers from ChatGPT, Claude, Gemini and Perplexity. ' + U['index'])))

    # ------------------------------------------------------------------ 7 chapter 2: checks + 10 steps
    checks = [
        (t('AI-crawlers mogen lezen', 'AI crawlers may read'), t('OAI-SearchBot, Claude-SearchBot, PerplexityBot, Google-Extended en Bingbot zijn toegestaan in robots.txt en je firewall.', 'OAI-SearchBot, Claude-SearchBot, PerplexityBot, Google-Extended and Bingbot are allowed in robots.txt and your firewall.')),
        (t('Tekst zonder JavaScript', 'Text without JavaScript'), t('Je belangrijkste tekst staat in de HTML. Veel AI-crawlers voeren geen JavaScript uit.', 'Your main text is in the HTML. Many AI crawlers do not run JavaScript.')),
        (t('Organization-schema', 'Organization schema'), t('Code op je homepage die zegt wie je bent, waar je zit en welke profielen bij je horen (sameAs).', 'Code on your homepage that says who you are, where you are and which profiles are yours (sameAs).')),
        ('Wikipedia en Wikidata', t('Een betrouwbare beschrijving van je bedrijf die AI kent en gebruikt.', 'A trusted description of your company that AI knows and uses.')),
        (t('Actuele sitemap', 'Fresh sitemap'), t('Een sitemap met juiste datums, aangemeld bij Google en Bing. Bing voedt ook Copilot.', 'A sitemap with correct dates, submitted to Google and Bing. Bing also feeds Copilot.')),
        (t('Taalversies', 'Language versions'), t('Verkoop je in Nederland en daarbuiten? Dan een Nederlandse en een Engelse versie, goed gekoppeld.', 'Selling in the Netherlands and beyond? Then a Dutch and an English version, linked properly.')),
        ('llms.txt', t('Een kort overzicht van je belangrijkste pagina\'s voor AI-tools. Klein werk, kleine winst.', 'A short overview of your key pages for AI tools. Small effort, small gain.')),
    ]
    steps = [
        t('Maak een lijst van 20 vragen die kopers in jouw markt stellen.', 'List 20 questions buyers in your market ask.'),
        t('Stel ze aan ChatGPT, Claude, Gemini en Perplexity. Noteer wie er genoemd wordt.', 'Ask them to ChatGPT, Claude, Gemini and Perplexity. Note who gets named.'),
        t('Zet de AI-crawlers open in robots.txt en in je firewall.', 'Open up the AI crawlers in robots.txt and in your firewall.'),
        t('Zorg dat je belangrijkste tekst in de HTML staat, zonder JavaScript.', 'Make sure your main text is in the HTML, without JavaScript.'),
        t('Voeg Organization-schema toe, met links naar LinkedIn en Wikidata.', 'Add Organization schema, with links to LinkedIn and Wikidata.'),
        t('Begin elke belangrijke pagina met een antwoord van twee zinnen.', 'Start every key page with a two-sentence answer.'),
        t('Publiceer eigen cijfers, zoals een benchmark. Die worden geciteerd.', 'Publish your own numbers, like a benchmark. Those get cited.'),
        t('Zorg voor vermeldingen in gidsen, vergelijkers en vakmedia van je sector.', 'Get mentioned in your sector\'s directories, comparison sites and trade media.'),
        t('Verkoop je internationaal? Maak elke pagina ook in het Engels.', 'Selling internationally? Make every page in English too.'),
        t('Meet AI-verkeer in GA4 en stel je 20 vragen elke maand opnieuw.', 'Measure AI traffic in GA4 and ask your 20 questions again every month.'),
    ]
    page(head(t('Hoofdstuk 02', 'Chapter 02'), t('Zo kom je in AI-antwoorden', 'How to get into AI answers')) + f'''
    <div class="cols w55">
      <div><h3>{t('De 7 websitechecks', 'The 7 website checks')}</h3><p class="small">{t('Dezelfde checks als in de B2B GEO Index.', 'The same checks as in the B2B GEO Index.')}</p>
        <div class="checks">{''.join(f'<div class="ck"><i></i><div><h4>{a}</h4><p>{b}</p></div></div>' for a, b in checks)}</div></div>
      <div><h3>{t('GEO in 10 stappen', 'GEO in 10 steps')}</h3>
        <ol class="steps">{''.join(f'<li><b>{i+1}</b><span>{s}</span></li>' for i, s in enumerate(steps))}</ol>
        <div class="cta-box"><h4>{t('Gratis: check je eigen website', 'Free: check your own website')}</h4><p>{t('In 30 seconden je websitescore, en het verschil met de koploper in je sector.', 'Your website score in 30 seconds, and your gap with the leader in your sector.')}</p><b>{U['check']}</b></div></div>
    </div>''' + src(t('Bron JavaScript: Vercel, The rise of the AI crawler (2024): geen van de grote AI-crawlers voerde JavaScript uit.', 'Source on JavaScript: Vercel, The rise of the AI crawler (2024): none of the major AI crawlers ran JavaScript.')))

    # ------------------------------------------------------------------ 8 chapter 3: dashboards
    ph_names = [p[1] for p in phases]
    import math
    cx, cy, r = 100, 100, 66
    nodes = ''
    for i, nm in enumerate(ph_names):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        nodes += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" class="fw{i+1}"/><text x="{x:.1f}" y="{y+3.5:.1f}" class="fwt">{phases[i][0]}</text>'
        lx, ly = cx + (r + 34) * math.cos(a), cy + (r + 34) * math.sin(a)
        anchor = 'middle' if abs(math.cos(a)) < 0.3 else ('start' if math.cos(a) > 0 else 'end')
        nodes += f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="{anchor}" class="fwl">{nm}</text>'
    flywheel = f'''<svg viewBox="-40 -14 280 228" class="fw"><circle cx="100" cy="100" r="66" class="fwring"/>
      <path d="M100 34 A66 66 0 0 1 162.8 79.6" class="fwarc"/><text x="100" y="98" class="fwc">GEO</text><text x="100" y="112" class="fwc2">{t('in elke fase', 'in every phase')}</text>{nodes}</svg>'''
    funnel = [(t('Bezoekers', 'Visitors'), '10.000' if nl else '10,000', 100, ''), (t('Leads', 'Leads'), '1.500' if nl else '1,500', 62, '15%'),
              (t('Gesprekken', 'Meetings'), '375', 38, '25%'), (t('Klanten', 'Clients'), '150', 22, '40%')]
    funnel_html = ''.join(f'<div class="fn"><span class="fnl">{a}</span><span class="fnb"><i style="width:{w}%"></i><em>{v}</em></span><b>{c}</b></div>' for a, v, w, c in funnel)
    triggers = [(t('Gids gedownload', 'Guide downloaded'), t('Welkomstmail met de gids + tag in CRM', 'Welcome email with the guide + CRM tag'), t('direct', 'instant')),
                (t('Prijspagina 3x bekeken', 'Pricing page viewed 3x'), t('Seintje naar sales + ROI-rekenhulp', 'Alert to sales + ROI calculator'), t('5 min', '5 min')),
                (t('Demo aangevraagd', 'Demo requested'), t('Agendalink + voorbereidingsmail', 'Calendar link + prep email'), t('1 min', '1 min')),
                (t('Bezoek via ChatGPT', 'Visit via ChatGPT'), t('Tag "AI-bron" + pagina met bewijs', 'Tag "AI source" + proof page'), t('direct', 'instant'))]
    trig_html = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in triggers)
    personas = [('CMO', [t('ROI en pipeline', 'ROI and pipeline'), t('Team op één lijn', 'Team alignment'), t('Merk en strategie', 'Brand and strategy')]),
                ('COO', [t('Efficiëntie', 'Efficiency'), t('Systemen koppelen', 'Connecting systems'), t('Opschalen', 'Scaling up')]),
                ('CFO', [t('Budget onderbouwen', 'Budget case'), t('Kosten per klant', 'Cost per client'), t('Effect op omzet', 'Revenue impact')])]
    pers_html = ''.join(f'<div class="pp"><b>{p}</b>' + ''.join(f'<span>{x}</span>' for x in xs) + '</div>' for p, xs in personas)
    page(head(t('Hoofdstuk 03', 'Chapter 03'), t('Overzicht in beeld', 'The overview in pictures'), t('Vier dashboards die laten zien hoe je systeem werkt.', 'Four dashboards that show how your system works.')) + f'''
    <div class="dash">
      <div class="dc"><h3>{t('UNIFY-vliegwiel', 'UNIFY flywheel')}</h3><p class="small">{t('De vijf fasen versterken elkaar. Gebruik het als blauwdruk voor je werk.', 'The five phases reinforce each other. Use it as the blueprint for your work.')}</p>{flywheel}</div>
      <div class="dc"><h3>{t('Funnelheatmap', 'Funnel heatmap')}</h3><p class="small">{t('Waar haken mensen af tussen bezoek, lead, gesprek en klant? Daar zit je eerste winst.', 'Where do people drop off between visit, lead, meeting and client? That is where your first win is.')}</p>
        <div class="funnel">{funnel_html}</div><p class="tiny">{t('Rekenvoorbeeld met afgeronde getallen.', 'Worked example with round numbers.')}</p></div>
      <div class="dc"><h3>{t('Triggerkaart', 'Trigger map')}</h3><p class="small">{t('Koppel elke actie van een koper aan een automatische reactie.', 'Link every buyer action to an automatic response.')}</p>
        <table class="tbl"><tr><th>{t('Actie', 'Action')}</th><th>{t('Reactie', 'Response')}</th><th>{t('Tijd', 'Time')}</th></tr>{trig_html}</table></div>
      <div class="dc"><h3>{t('Personapaden', 'Persona paths')}</h3><p class="small">{t('Wat elke beslisser wil horen. Gebruik het voor je prompts en je content.', 'What each decision maker wants to hear. Use it for your prompts and your content.')}</p><div class="pps">{pers_html}</div></div>
    </div>
    <div class="note"><h4>{t('Zo pas je het toe', 'How to apply it')}</h4><p>{t('Zet de dashboards in een gedeelde werkplek zoals Notion of Miro. Bespreek het vliegwiel en de heatmap elke maand. Houd de triggerkaart en de personapaden actueel als je systeem verandert.',
        'Put the dashboards in a shared workspace like Notion or Miro. Review the flywheel and the heatmap every month. Keep the trigger map and persona paths up to date as your system changes.')}</p></div>''')

    # ------------------------------------------------------------------ 9 chapter 4: stack (1)
    blocks = [
        (t('Promptbibliotheek per funnelfase', 'Prompt library per funnel stage'), t('Overal dezelfde, relevante boodschap.', 'The same, relevant message everywhere.'),
         t('Maak prompts voor bewustwording, overweging en beslissing. Gebruik ze voor nurture-mails, advertenties en antwoorden op bezwaren. Laat ze draaien op gebeurtenissen in je CRM.', 'Build prompts for awareness, consideration and decision. Use them for nurture emails, ads and answers to objections. Trigger them from events in your CRM.'),
         t('Notion als prompthub, Claude of ChatGPT, verdeling via Make of Zapier.', 'Notion as prompt hub, Claude or ChatGPT, distribution via Make or Zapier.')),
        (t('CRM-tags, scoring en signalen', 'CRM tags, scoring and signals'), t('Leaddata die je direct kunt gebruiken.', 'Lead data you can act on right away.'),
         t('Tag leads op rol, gedrag, bron en fase, bijvoorbeeld "CFO / beslisfase / hoge interesse". Geef punten voor gedrag, zoals een bezoek aan de prijspagina. Start nurture en salesalerts op basis van score en tags.', 'Tag leads by role, behaviour, source and stage, for example "CFO / decision stage / high intent". Score behaviour, like a pricing page visit. Start nurture and sales alerts based on score and tags.'),
         t('HubSpot, Brevo of Salesforce, verrijking met Apollo, AI voor korte samenvattingen.', 'HubSpot, Brevo or Salesforce, enrichment with Apollo, AI for short summaries.')),
        (t('Automatiseringen op gebeurtenissen', 'Event-driven automations'), t('Flows die meebewegen met de koper.', 'Flows that move with the buyer.'),
         t('Werk met gebeurtenis, voorwaarde, actie. Voorbeeld: prijspagina 3 keer bekeken in 48 uur, score 90, AI maakt een ROI-overzicht voor finance en de accountmanager krijgt een seintje in Slack.', 'Work with event, condition, action. Example: pricing page viewed 3 times in 48 hours, score 90, AI writes an ROI overview for finance and the account manager gets an alert in Slack.'),
         t('Make of Zapier, een AI-API, Slack of taken in je CRM.', 'Make or Zapier, an AI API, Slack or CRM tasks.')),
    ]
    def blk(i, a, purpose, how, stack):
        return (f'<div class="blk"><div class="blk-n">{i}</div><div><h3>{a}</h3><p class="purpose">{purpose}</p><p>{how}</p>'
                f'<p class="stack"><b>Stack:</b> {stack}</p></div></div>')
    page(head(t('Hoofdstuk 04', 'Chapter 04'), t('De uitvoering', 'Execution'), t('Verbinden is het zenuwstelsel van je groeimotor. Zo maak je van een plan een systeem dat zelf loopt.', 'Integration is the nervous system of your growth engine. This is how a plan becomes a system that runs itself.'))
         + f'<p class="lead">{t("Losse tools geven gemiste signalen. Losse teams geven andere prioriteiten. Losse data geeft slechte beslissingen. Met deze zes bouwstenen krijgt de juiste persoon de juiste boodschap op het juiste moment, automatisch.", "Loose tools mean missed signals. Loose teams mean different priorities. Loose data means poor decisions. With these six building blocks the right person gets the right message at the right moment, automatically.")}</p>'
         + ''.join(blk(i + 1, *b) for i, b in enumerate(blocks))
         + f'<div class="band short" style="background-image:url({IMG}team-laptops.jpg)"></div>')

    # ------------------------------------------------------------------ 10 chapter 4: stack (2) + sprint
    blocks2 = [
        (t('Nurture per segment en intentie', 'Nurture by segment and intent'), t('Van interesse naar actie, in het juiste tempo.', 'From interest to action, at the right pace.'),
         t('Maak tracks per rol, branche en klantprofiel. Laat e-mail, ads en chat samenwerken. AI past toon en tempo aan op gedrag.', 'Build tracks per role, industry and client profile. Let email, ads and chat work together. AI adjusts tone and pace to behaviour.'),
         t('Brevo, HubSpot of ActiveCampaign. LinkedIn en Meta voor retargeting.', 'Brevo, HubSpot or ActiveCampaign. LinkedIn and Meta for retargeting.')),
        (t('Zichtbaarheid: dashboards en funnelinzicht', 'Visibility: dashboards and funnel insight'), t('Prestaties die iedereen ziet.', 'Performance everyone can see.'),
         t('Laat per fase zien hoe snel leads gaan, waar ze afhaken en wat het oplevert. Meet ook verkeer uit AI-assistenten en hoe vaak AI je noemt.', 'Show per stage how fast leads move, where they drop off and what it brings in. Also measure traffic from AI assistants and how often AI names you.'),
         t('Looker Studio, GA4, rapportages in je CRM, de B2B GEO Index.', 'Looker Studio, GA4, CRM reports, the B2B GEO Index.')),
    ]
    sprint = [
        (t('Week 1', 'Week 1'), t('CRM-audit, tags en leadscoring. GEO-nulmeting: stel je 20 koopvragen aan vier assistenten.', 'CRM audit, tags and lead scoring. GEO baseline: ask your 20 buyer questions to four assistants.')),
        (t('Week 2', 'Week 2'), t('Nurtureflows en alerts live. AI-crawlers, schema en tekst zonder JavaScript op orde.', 'Nurture flows and alerts live. AI crawlers, schema and text without JavaScript sorted.')),
        (t('Week 3', 'Week 3'), t('Retargeting per fase. Eerste pagina\'s die direct antwoord geven op koopvragen.', 'Retargeting per stage. First pages that answer buyer questions directly.')),
        (t('Week 4', 'Week 4'), t('Dashboards bouwen, de top 3 flows verbeteren en je koopvragen opnieuw meten.', 'Build dashboards, improve the top 3 flows and measure your buyer questions again.')),
    ]
    page(head(t('Hoofdstuk 04', 'Chapter 04'), t('De uitvoering', 'Execution'))
         + ''.join(blk(i + 4, *b) for i, b in enumerate(blocks2))
         + f'''<div class="blk"><div class="blk-n">6</div><div><h3>{t('De 30-dagensprint', 'The 30-day sprint')}</h3><p class="purpose">{t('Snel starten. Sneller leren.', 'Launch fast. Learn faster.')}</p>
           <div class="sprint">{''.join(f'<div><b>{w}</b><p>{s}</p></div>' for w, s in sprint)}</div>
           <p class="stack"><b>Stack:</b> {t('Monday.com of Asana voor planning, Slack en Notion-playbooks.', 'Monday.com or Asana for planning, Slack and Notion playbooks.')}</p></div></div>
         <div class="note"><h4>{t('Een goede eerste set: 5 automatiseringen', 'A good first set: 5 automations')}</h4>
         {ul([t('Prijsinteresse: seintje naar sales en een ROI-overzicht', 'Pricing interest: alert to sales and an ROI overview'), t('Opvolging na gebruik van de ROI-tool', 'Follow-up after using the ROI tool'),
              t('No-show: automatisch een nieuwe afspraak aanbieden', 'No-show: automatically offer a new slot'), t('Chat die vragen stelt en warme leads doorzet', 'Chat that asks questions and passes on warm leads'),
              t('MQL-alert: lead haalt de drempel, sales krijgt alle context', 'MQL alert: lead hits the threshold, sales gets the full context')], 'dots two')}</div>''')

    # ------------------------------------------------------------------ 11 chapter 5: 25-point check
    groups = [
        (t('Gevonden worden in Google en AI', 'Found in Google and AI'), [
            t('We staan in de top 10 van Google voor onze 10 belangrijkste zoekwoorden', 'We rank in Google\'s top 10 for our 10 most important keywords'),
            t('AI-assistenten noemen ons bij minstens de helft van onze koopvragen', 'AI assistants name us for at least half of our buyer questions'),
            t('AI-crawlers mogen onze site lezen en de tekst staat er zonder JavaScript', 'AI crawlers may read our site and the text is there without JavaScript'),
            t('We staan in de gidsen en vergelijkers die AI in onze sector gebruikt', 'We are listed in the directories and comparison sites AI uses in our sector'),
            t('We meten verkeer uit AI-assistenten apart in GA4', 'We measure traffic from AI assistants separately in GA4')]),
        (t('Conversie', 'Conversion'), [
            t('Elke belangrijke pagina heeft één duidelijke vervolgstap', 'Every key page has one clear next step'),
            t('Onze homepage zegt in één zin wat we doen en voor wie', 'Our homepage says in one sentence what we do and for whom'),
            t('We hebben een gratis download of tool die past bij onze koper', 'We have a free download or tool that fits our buyer'),
            t('Formulieren vragen alleen wat echt nodig is', 'Forms only ask what is really needed'),
            t('We tonen bewijs: cases, cijfers, logo\'s of reviews', 'We show proof: cases, numbers, logos or reviews')]),
        (t('Automatisering', 'Automation'), [
            t('Elke nieuwe lead krijgt binnen 5 minuten een reactie', 'Every new lead gets a response within 5 minutes'),
            t('We hebben nurtureflows per fase of rol', 'We have nurture flows per stage or role'),
            t('Leads krijgen tags op bron, rol en gedrag', 'Leads get tags for source, role and behaviour'),
            t('Leadscoring geeft automatisch een seintje aan sales', 'Lead scoring automatically alerts sales'),
            t('We hergebruiken content in e-mail, social en ads', 'We reuse content in email, social and ads')]),
        (t('Overdracht naar sales', 'Handoff to sales'), [
            t('Marketing en sales gebruiken dezelfde definitie van een goede lead', 'Marketing and sales use the same definition of a good lead'),
            t('Sales ziet wat een lead eerder bekeek', 'Sales sees what a lead looked at before'),
            t('Er is een vaste termijn voor opvolging van elke lead', 'There is a fixed follow-up time for every lead'),
            t('Sales vertelt terug waarom leads niet kopen', 'Sales reports back why leads do not buy'),
            t('Klantenservice deelt vragen die steeds terugkomen', 'Customer service shares questions that keep coming back')]),
        ('ROI', [
            t('We kennen onze kosten per lead per kanaal', 'We know our cost per lead per channel'),
            t('We kennen onze CAC en terugverdientijd', 'We know our CAC and payback period'),
            t('Finance kent en steunt ons marketingplan', 'Finance knows and supports our marketing plan'),
            t('We meten omzet per kanaal, niet alleen klikken', 'We measure revenue per channel, not just clicks'),
            t('We stoppen elk kwartaal met wat niet werkt', 'Every quarter we stop what does not work')]),
    ]
    k = 0
    gh = ''
    for g, items in groups:
        li = ''
        for x in items:
            k += 1
            li += f'<li><i></i><b>{k}</b><span>{x}</span></li>'
        gh += f'<div class="aud-g"><h4>{g}</h4><ul class="aud">{li}</ul></div>'
    page(head(t('Hoofdstuk 05', 'Chapter 05'), t('Diagnose en verbeteren', 'Diagnose and improve'), t('Los eerst op wat je remt. Schaal daarna met vertrouwen. Vink aan wat klopt en tel je punten.', 'Fix what slows you down first. Then scale with confidence. Tick what is true and count your points.'))
         + f'<div class="audit">{gh}</div>'
         + f'''<div class="score"><div><b>0 - 10</b><span>{t('Versnipperd', 'Fragmented')}</span></div><div><b>11 - 19</b><span>{t('Verbonden', 'Integrated')}</span></div><div><b>20 - 25</b><span>{t('Schaalbaar', 'Scalable')}</span></div>
           <p>{t('Jouw score:', 'Your score:')} <u>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</u> / 25</p></div>''')

    # ------------------------------------------------------------------ 12 chapter 5: maturity, first fix, example
    page(head(t('Hoofdstuk 05', 'Chapter 05'), t('Van versnipperd naar schaalbaar', 'From fragmented to scalable')) + f'''
    <div class="mat">
      <div class="m1"><b>1</b><h3>{t('Versnipperd', 'Fragmented')}</h3><p>{t('Losse tools, handwerk, geen gedeeld beeld. AI noemt je zelden.', 'Loose tools, manual work, no shared view. AI rarely names you.')}</p></div>
      <div class="m2"><b>2</b><h3>{t('Verbonden', 'Integrated')}</h3><p>{t('Systemen werken samen, leads lopen door, sales ziet context. Je site is goed leesbaar voor AI.', 'Systems work together, leads flow, sales sees context. Your site is easy for AI to read.')}</p></div>
      <div class="m3"><b>3</b><h3>{t('Schaalbaar', 'Scalable')}</h3><p>{t('Geautomatiseerd en voorspelbaar. Je wordt genoemd in AI-antwoorden en meet dat elke maand.', 'Automated and predictable. You get named in AI answers and measure it every month.')}</p></div>
    </div>
    <div class="cols">
      <div><h3>{t('Het eerste-fix-playbook', 'The first-fix playbook')}</h3>
        <p>{t('Kies de rem die het meeste oplevert als je hem loslaat. Begin simpel:', 'Pick the constraint that frees up the most when you remove it. Start simple:')}</p>
        {ul([t('Verbind de triggers die nu nog handwerk zijn', 'Connect the triggers that are still manual'), t('Stel je leadscoring opnieuw af met sales', 'Retune your lead scoring with sales'),
             t('Haal frictie uit de opvolging: sneller, persoonlijker', 'Remove friction from follow-up: faster, more personal'), t('Laat AI-crawlers toe als ze nu geblokkeerd worden', 'Allow AI crawlers if they are blocked today')])}
        <p>{t('Doe de 25-puntencheck elk kwartaal opnieuw. Zo zie je wat werkt.', 'Repeat the 25-point check every quarter. That shows you what works.')}</p></div>
      <div class="note"><h4>{t('Voorbeeld: afhakers halverwege de funnel', 'Example: drop-off in the middle of the funnel')}</h4>
        <p>{t('Veel verkeer en leads, maar weinig deals? Kijk wanneer finance aanschuift. Laat AI salesgesprekken en CRM-tijdlijnen analyseren.', 'Plenty of traffic and leads, but few deals? Look at when finance joins. Let AI analyse sales calls and CRM timelines.')}</p>
        <p>{t('Komt de CFO pas laat in beeld, geef dan eerder ROI-duidelijkheid: een rekenhulp en opvolgmails die over geld gaan, niet over features.', 'If the CFO only shows up late, give ROI clarity earlier: a calculator and follow-up emails about money, not features.')}</p>
        <p><b>{t('Waarom dit werkt:', 'Why this works:')}</b> {t('het juiste inzicht plus slimme uitvoering geeft minder frictie en meer deals.', 'the right insight plus smart execution means less friction and more deals.')}</p></div>
    </div>
    <div class="band" style="background-image:url({IMG}team-notes.jpg)"></div>''')

    # ------------------------------------------------------------------ 13 chapter 6: distribution (1)
    page(head(t('Hoofdstuk 06', 'Chapter 06'), t('Distributie', 'Distribution'), t('Schaalbare content. Slimmere gesprekken. Vaste vraag naar je diensten.', 'Scalable content. Smarter conversations. Steady demand.')) + f'''
    <p class="lead">{t('Distributie is waar strategie zichtbaar wordt. Elke post, mail en advertentie moet kunnen leiden tot een goede lead. En elke vermelding op een andere site helpt AI om jou te noemen.',
                       'Distribution is where strategy becomes visible. Every post, email and ad should be able to lead to a good lead. And every mention on another site helps AI name you.')}</p>
    <div class="cols">
      <div><h3>{t('Contentpijlers', 'Content pillars')}</h3>
        {ul([f'<b>{t("Pijnpunten", "Pain points")}:</b> {t("laat zien dat je de problemen kent.", "show you understand the problems.")}',
             f'<b>{t("Oplossingen", "Solutions")}:</b> {t("laat zien hoe je ze echt oplost.", "show how you really fix them.")}',
             f'<b>{t("Inzichten", "Insights")}:</b> {t("deel ideeën die vooruit kijken.", "share forward-looking ideas.")}',
             f'<b>{t("Eigen cijfers", "Your own data")}:</b> {t("benchmarks en onderzoek. Dit wordt het vaakst geciteerd, ook door AI.", "benchmarks and research. This gets cited most, by AI too.")}'])}
        <p class="small">{t('Sluit elke post af met één duidelijke vervolgstap, zoals een link naar je gids of tool. Vraag niet om een codewoord in de reacties: zulke posts kregen sinds juli 2026 47% minder bereik dan gemiddeld (MagicPost).',
                            'End every post with one clear next step, like a link to your guide or tool. Do not ask for a keyword in the comments: since July 2026 such posts got 47% less reach than average (MagicPost).')}</p>
        <h3>{t('AI-antwoordmatrix voor berichten', 'AI response matrix for messages')}</h3>
        <p>{t('Laat AI binnenkomende berichten lezen en doorsturen op onderwerp en toon:', 'Let AI read incoming messages and route them by topic and tone:')}</p>
        {ul([t('Snel gesprek: warme leads', 'Quick call: warm leads'), t('Kennispad: wie nog leert', 'Resource path: people still learning'), t('Case: wie bewijs zoekt', 'Case study: people looking for proof'), t('ABM-aanpak: belangrijke accounts', 'ABM outreach: key accounts')], 'dots two')}</div>
      <div><h3>{t('Leadscoring met AI', 'Lead scoring with AI')}</h3>
        <table class="tbl sc"><tr><th>{t('Signaal', 'Signal')}</th><th>{t('Punten', 'Points')}</th></tr>
          <tr><td>{t('Like', 'Like')}</td><td>2</td></tr><tr><td>{t('Reactie', 'Comment')}</td><td>5</td></tr><tr><td>{t('Bericht (DM)', 'Message (DM)')}</td><td>10</td></tr>
          <tr><td>{t('Bericht als "ROI van ads is laag"', 'Message like "ROI from ads is low"')}</td><td>20</td></tr><tr><td>{t('Belangrijk account', 'Key account')}</td><td>x 1,5</td></tr></table>
        <p class="small">{t('Sales krijgt een seintje zodra een lead de drempel haalt.', 'Sales gets an alert as soon as a lead hits the threshold.')}</p>
        <h3>{t('Kwalificeren met AI-chat', 'Qualify with AI chat')}</h3>
        {ul([t('Stel 1 of 2 belangrijke vragen', 'Ask 1 or 2 key questions'), t('Geef punten aan de antwoorden', 'Score the answers'), t('Stuur de beste leads direct naar sales', 'Send the best leads straight to sales'),
             t('Label de chat altijd als AI-assistent', 'Always label the chat as an AI assistant')])}</div>
    </div>
    <div class="band" style="background-image:url({IMG}duo-men.jpg)"></div>''')

    # ------------------------------------------------------------------ 14 chapter 6: distribution (2)
    page(head(t('Hoofdstuk 06', 'Chapter 06'), t('Distributie', 'Distribution')) + f'''
    <div class="cols">
      <div><h3>{t('Persoonlijke e-mails op gedrag', 'Personal emails based on behaviour')}</h3>
        <p>{t('Segmenteer op rol, branche en gedrag. Start een reeks na een actie:', 'Segment by role, industry and behaviour. Start a sequence after an action:')}</p>
        <table class="tbl"><tr><th>{t('Actie', 'Action')}</th><th>{t('Reeks', 'Sequence')}</th></tr>
          <tr><td>{t('Download', 'Download')}</td><td>{t('Tips en een volgende stap', 'Tips and a next step')}</td></tr>
          <tr><td>Webinar</td><td>{t('Video en een case', 'Video and a case study')}</td></tr>
          <tr><td>{t('Bezoek prijspagina', 'Pricing page visit')}</td><td>{t('Uitnodiging voor een gratis check', 'Invitation to a free check')}</td></tr></table>
        <h3>{t('Evergreen nurture', 'Evergreen nurture')}</h3>
        {ul([t('Wissel elke maand blogs, video\'s en miniguides af', 'Rotate blogs, videos and mini guides every month'), t('Test onderwerpregels en vorm automatisch, schaal wat wint', 'Test subject lines and formats automatically, scale what wins'),
             t('Vraag tevreden klanten automatisch om een aanbeveling', 'Automatically ask happy clients for a referral')])}
        <h3>{t('Retargeting met AI', 'AI-driven retargeting')}</h3>
        {ul([t('Advertenties per fase: kennismaken, overwegen, beslissen', 'Ads per stage: awareness, consideration, decision'), t('LinkedIn, Google en Meta, met CRM-data als basis', 'LinkedIn, Google and Meta, based on CRM data'),
             t('Laat AI koppen en beelden per doelgroep testen', 'Let AI test headlines and images per audience')])}</div>
      <div class="note geo"><h4>{t('GEO-distributie: zorg dat anderen over je schrijven', 'GEO distribution: get others to write about you')}</h4>
        <p>{t('AI noemt bedrijven die op andere plekken vaak goed beschreven staan. Dit zijn de plekken die tellen:', 'AI names companies that are described well and often in other places. These are the places that count:')}</p>
        {ul([t('Vakmedia en nieuwssites in je sector', 'Trade media and news sites in your sector'), t('Gidsen en vergelijkers, zoals consultancy.nl, Sortlist en Clutch', 'Directories and comparison sites, like consultancy.nl, Sortlist and Clutch'),
             t('Wikipedia en Wikidata, als je bedrijf daar aan de regels voldoet', 'Wikipedia and Wikidata, if your company meets their rules'), t('Reviews op platforms die kopers gebruiken', 'Reviews on platforms buyers use'),
             t('Podcasts, LinkedIn-artikelen en gastblogs', 'Podcasts, LinkedIn articles and guest posts'), t('Eigen onderzoek dat anderen overnemen', 'Your own research that others pick up')])}
        <p><b>{t('Meet het:', 'Measure it:')}</b> {t('stel elke maand dezelfde koopvragen aan AI en kijk of je vaker genoemd wordt. In de B2B GEO Index zie je de bronnen per sector.', 'ask AI the same buyer questions every month and check if you get named more often. The B2B GEO Index shows the sources per sector.')}</p></div>
    </div>
    <div class="band" style="background-image:url({IMG}team-teal.jpg)"></div>''')

    # ------------------------------------------------------------------ 15 quick-start checklist
    qs = [
        (t('Contentkalender', 'Content calendar'), t('Plan drie sterke posts per week, elk met één duidelijke vervolgstap.', 'Plan three strong posts a week, each with one clear next step.')),
        (t('GEO-nulmeting', 'GEO baseline'), t('Stel 20 koopvragen aan ChatGPT, Claude, Gemini en Perplexity en noteer wie er genoemd wordt.', 'Ask 20 buyer questions to ChatGPT, Claude, Gemini and Perplexity and note who gets named.')),
        (t('Website leesbaar voor AI', 'Website readable for AI'), t('AI-crawlers toegestaan, tekst zonder JavaScript, Organization-schema, actuele sitemap.', 'AI crawlers allowed, text without JavaScript, Organization schema, fresh sitemap.')),
        (t('AI-chat', 'AI chat'), t('Een chat die vragen stelt, kwalificeert en warme leads direct doorzet.', 'A chat that asks questions, qualifies and passes on warm leads right away.')),
        (t('Leadscoring', 'Lead scoring'), t('Punten voor gedrag en een seintje aan sales bij de drempel.', 'Points for behaviour and an alert to sales at the threshold.')),
        (t('E-mailflows', 'Email flows'), t('3 of 4 reeksen op gedrag: download, webinar, prijspagina, demo.', '3 or 4 sequences based on behaviour: download, webinar, pricing page, demo.')),
        (t('Evergreen nurture', 'Evergreen nurture'), t('Elke maand nieuwe content in de rotatie, met A/B-tests.', 'New content in the rotation every month, with A/B tests.')),
        (t('Retargeting', 'Retargeting'), t('CRM-data naar je advertentieplatforms, campagnes per fase.', 'CRM data to your ad platforms, campaigns per stage.')),
        (t('Maandelijkse meting', 'Monthly review'), t('Leads, deals, ROI en AI-vermeldingen in één dashboard.', 'Leads, deals, ROI and AI mentions in one dashboard.')),
    ]
    page(head(t('Direct aan de slag', 'Get started'), t('Checklist om te starten', 'Quick-start checklist')) + f'''
    <div class="qs">{''.join(f'<div class="q"><i></i><div><h4>{a}</h4><p>{b}</p></div></div>' for a, b in qs)}</div>
    <div class="results"><h3>{t('Wat je gaat zien', 'What you will see')}</h3>
      <div class="r4">{''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in [
        (t('Warme leads', 'Warm leads'), t('direct herkend en opgevolgd', 'spotted and followed up right away')), (t('Persoonlijk', 'Personal'), t('op schaal, zonder extra mensen', 'at scale, without extra people')),
        (t('Genoemd in AI', 'Named in AI'), t('vaker in de antwoorden die kopers lezen', 'more often in the answers buyers read')), (t('Voorspelbaar', 'Predictable'), t('ROI uit processen die zelf lopen', 'ROI from processes that run themselves'))])}</div></div>
    <div class="band" style="background-image:url({IMG}duo-sitting.jpg)"></div>''')

    # ------------------------------------------------------------------ 16 chapter 7: retain
    ret = [
        (t('Voorspel opzeggingen', 'Predict churn'), t('Zie minder gebruik of een trage start op tijd en start een persoonlijke herstartflow.', 'Spot lower usage or a slow start in time and launch a personal win-back flow.')),
        (t('Van start naar ambassadeur', 'From activation to advocacy'), t('Breng nieuwe klanten snel naar hun "het werkt"-moment. Help direct als ze vastlopen.', 'Get new clients to their "this works" moment fast. Help right away when they get stuck.')),
        (t('Upsell op het juiste moment', 'Upsell at the right time'), t('Bied meer aan bij een mijlpaal of limiet, passend bij het gedrag van de klant.', 'Offer more at a milestone or limit, matched to the client\'s behaviour.')),
        (t('Feedback die iets oplevert', 'Feedback that leads somewhere'), t('Meet NPS op vaste momenten. Laat AI elke week de patronen samenvatten voor je roadmap.', 'Measure NPS at fixed moments. Let AI summarise the patterns every week for your roadmap.')),
        (t('Maak klanten je kanaal', 'Make clients your channel'), t('Een besloten groep voor topklanten om kennis te delen. Beloon wie bijdraagt.', 'A private group where top clients share knowledge. Reward those who contribute.')),
        (t('Referral-loops', 'Referral loops'), t('Een eigen link per klant, met beloning voor beide kanten. Meet per groep.', 'A personal link per client, with a reward for both sides. Measure per cohort.')),
        (t('Reken de waarde uit', 'Model the value'), t('Bereken de LTV per segment en kanaal. Investeer in de groepen die het meeste opleveren.', 'Calculate LTV per segment and channel. Invest in the cohorts that bring in the most.')),
        (t('Maak succes zichtbaar', 'Make success visible'), t('Korte cases van klantresultaten in je content. Dat helpt verkoop, retentie en GEO.', 'Short case studies of client results in your content. That helps sales, retention and GEO.')),
        (t('Test retentie als performance', 'Test retention like performance'), t('Elke week één test. Houd een playbook bij per segment. Stop wat niet werkt.', 'One test every week. Keep a playbook per segment. Stop what does not work.')),
    ]
    page(head(t('Hoofdstuk 07', 'Chapter 07'), t('Behouden en laten groeien', 'Retain and compound growth'), t('Goede marketing stopt niet bij de verkoop. Maak elke klant meer waard, met minder moeite.', 'Great marketing does not stop at the sale. Make every client worth more, with less effort.')) + f'''
    <div class="ret">{''.join(f'<div class="rt"><b>{i+1}</b><h4>{a}</h4><p>{b}</p></div>' for i, (a, b) in enumerate(ret))}</div>
    <div class="note"><h4>{t('Samengevat', 'In short')}</h4><p>{t('Retentie gaat niet alleen over loyaliteit. Het is je hefboom: elke mail, functie en gesprek levert waarde en versterkt de relatie. Wat je test, groeit.',
        'Retention is not only about loyalty. It is your lever: every email, feature and conversation delivers value and strengthens the relationship. What you test, compounds.')}</p></div>
    <div class="band short" style="background-image:url({IMG}team-board.jpg)"></div>''')

    # ------------------------------------------------------------------ 17 ROI calculator
    D = (lambda s: s) if not nl else (lambda s: s.replace(',', 'X').replace('.', ',').replace('X', '.'))
    roi = [
        ('A', t('Marketingbudget per maand', 'Marketing budget per month'), '', D('€5,000')),
        ('B', t('Leads per maand', 'Leads per month'), '', '50'),
        ('', t('Kosten per lead', 'Cost per lead'), 'A / B', D('€100')),
        ('C', t('Conversie van lead naar klant', 'Conversion from lead to client'), '', '10%'),
        ('', t('Nieuwe klanten per maand', 'New clients per month'), 'B x C', '5'),
        ('D', t('Omzet per klant per jaar', 'Revenue per client per year'), '', D('€12,000')),
        ('E', t('Brutomarge', 'Gross margin'), '', '60%'),
        ('', 'CAC', t('A / nieuwe klanten', 'A / new clients'), D('€1,000')),
        ('', t('Terugverdientijd in maanden', 'Payback period in months'), 'CAC / (D x E / 12)', D('1.7')),
        ('', t('ROI per klant in jaar 1', 'ROI per client in year 1'), '(D x E - CAC) / CAC', '620%'),
    ]
    page(head(t('Template', 'Template'), t('ROI-rekenhulp', 'ROI calculator'), t('Vul je eigen cijfers in. De rechterkolom is een rekenvoorbeeld.', 'Fill in your own numbers. The right column is a worked example.')) + f'''
    <table class="tbl roi"><tr><th></th><th>{t('Wat', 'What')}</th><th>{t('Formule', 'Formula')}</th><th>{t('Jouw cijfer', 'Your number')}</th><th>{t('Voorbeeld', 'Example')}</th></tr>
      {''.join(f'<tr><td class="k">{a}</td><td>{b}</td><td class="f">{c}</td><td class="fill"></td><td class="ex">{d}</td></tr>' for a, b, c, d in roi)}</table>
    <div class="cols">
      <div class="note"><h4>{t('Zo lees je dit', 'How to read this')}</h4><p>{t('In het voorbeeld verdient elke klant zijn kosten in minder dan twee maanden terug. Is jouw terugverdientijd langer dan 12 maanden, kijk dan eerst naar conversie en kosten per lead.',
        'In the example every client pays back its cost in under two months. If your payback period is longer than 12 months, look at conversion and cost per lead first.')}</p></div>
      <div class="cta-box"><h4>{t('Liever online rekenen?', 'Prefer to calculate online?')}</h4><p>{t('Gebruik onze gratis tools:', 'Use our free tools:')}</p><b>{U['funnel']}</b><br><b>{U['roi']}</b></div>
    </div>''')

    # ------------------------------------------------------------------ 18 contact
    page(f'''
    <div class="end">
      <div class="end-l"><i class="rule"></i><h1>{t('De volgende stap', 'Your next step')}</h1>
        <div class="nx"><b>1</b><div><h3>{t('Gratis AI-check', 'Free AI check')}</h3><p>{t('Je websitescore in 30 seconden, met het verschil met de koploper in je sector.', 'Your website score in 30 seconds, with your gap to the leader in your sector.')}</p><span>{U['check']}</span></div></div>
        <div class="nx"><b>2</b><div><h3>B2B GEO Index</h3><p>{t('Zie welke bedrijven AI noemt in jouw sector, en welke bronnen het gebruikt.', 'See which companies AI names in your sector, and which sources it uses.')}</p><span>{U['index']}</span></div></div>
        <div class="nx"><b>3</b><div><h3>Boardroom Quickscan</h3><p>{t('15 minuten met Ben: waar zit jouw snelste groei, in Google, LinkedIn en AI?', '15 minutes with Ben: where is your fastest growth, in Google, LinkedIn and AI?')}</p><span>{U['qs']}</span></div></div>
        <div class="contact"><b>boomingventure.com</b><br>info@boomingventure.com<br>{t('Rotterdam', 'Rotterdam, the Netherlands')}</div>
      </div>
      <div class="end-r"><div class="photo" style="background-image:url({IMG}duo-folders.jpg)"></div>
        <div class="meta"><p>{t('Auteur', 'Author')}: Ben Verschuur</p><p>{t('Versie', 'Version')}: 2.0</p><p>{t('Datum', 'Date')}: {t('december 2026', 'December 2026')}</p></div>
        <div class="srcs"><h4>{t('Bronnen', 'Sources')}</h4>
          <p>Forrester, The State of Business Buying 2026</p><p>{t('B2B GEO Index, meting van 1 december 2026', 'B2B GEO Index, measurement of 1 December 2026')}</p>
          <p>Vercel, The rise of the AI crawler (2024)</p><p>{t('MagicPost, analyse van LinkedIn-posts (2026)', 'MagicPost, analysis of LinkedIn posts (2026)')}</p></div></div>
    </div>
''', 'endpage', foot=False)

    css = open('guide.css').read().replace('__FONTS__', FONTS)
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{GUIDE}</title><style>{css}</style></head><body>{"".join(pages)}</body></html>'

if __name__ == '__main__':
    for lang in ('nl', 'en'):
        open(f'guide_{lang}.html', 'w', encoding='utf-8').write(build(lang))
    print('ok')
