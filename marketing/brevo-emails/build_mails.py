# -*- coding: utf-8 -*-
"""Brevo email templates for Booming Venture, NL and EN. Table layout, inline styles, no images."""
import json, html as H

SITE = 'https://boomingventure.com'
PDF = {
    'nl': SITE + '/wp-content/uploads/2026/12/Groeistrategiegids-UNIFY-2.0-Booming-Venture.pdf',
    'en': SITE + '/wp-content/uploads/2026/12/Growth-Strategy-Guide-UNIFY-2.0-Booming-Venture.pdf',
}
URL = {
    'nl': dict(home=SITE + '/nl/', check=SITE + '/nl/ai-check/', index=SITE + '/nl/b2b-geo-index/', qs=SITE + '/nl/boardroom-quickscan/', roi=SITE + '/nl/roi-forecaster/'),
    'en': dict(home=SITE + '/', check=SITE + '/ai-visibility-check/', index=SITE + '/b2b-geo-index/', qs=SITE + '/boardroom-quickscan/', roi=SITE + '/roi-forecaster/'),
}
UTM = '?utm_source=brevo&utm_medium=email&utm_campaign='

INK, MUTED, LINE, SOFT, NAVY, SKY, TEAL = '#0c1a2e', '#5b6b80', '#e2e8f0', '#f1f5f9', '#0a1526', '#0369a1', '#0f766e'
FONT = "font-family:Inter,'Segoe UI',Helvetica,Arial,sans-serif;"
HFONT = "font-family:'Space Grotesk','Segoe UI',Helvetica,Arial,sans-serif;"


def p(t, extra=''):
    return f'<p style="margin:0 0 16px;{FONT}font-size:16px;line-height:1.6;color:{INK};{extra}">{t}</p>'


def h1(t):
    return f'<h1 style="margin:0 0 16px;{HFONT}font-size:26px;line-height:1.2;font-weight:700;color:{INK};">{t}</h1>'


def btn(label, href, color=SKY):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 24px;"><tr>'
            f'<td style="border-radius:8px;background:{color};"><a href="{href}" target="_blank" '
            f'style="display:inline-block;padding:14px 24px;{FONT}font-size:16px;font-weight:600;color:#ffffff;text-decoration:none;border-radius:8px;">{label}</a></td></tr></table>')


def ul(items):
    rows = ''.join(f'<tr><td valign="top" style="padding:0 10px 10px 0;{FONT}font-size:16px;line-height:1.5;color:{TEAL};font-weight:700;">&#8226;</td>'
                   f'<td style="padding:0 0 10px;{FONT}font-size:16px;line-height:1.5;color:{INK};">{x}</td></tr>' for x in items)
    return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 16px;">{rows}</table>'


def ol(items):
    rows = ''.join(f'<tr><td valign="top" style="padding:0 12px 12px 0;"><div style="width:26px;height:26px;border-radius:13px;background:#e0f2fe;color:{SKY};{HFONT}font-size:14px;font-weight:700;text-align:center;line-height:26px;">{i+1}</div></td>'
                   f'<td style="padding:2px 0 12px;{FONT}font-size:16px;line-height:1.5;color:{INK};">{x}</td></tr>' for i, x in enumerate(items))
    return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 16px;">{rows}</table>'


def box(t):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 24px;"><tr>'
            f'<td style="background:{SOFT};border-left:4px solid #14b8a6;border-radius:6px;padding:16px 18px;{FONT}font-size:15px;line-height:1.55;color:{INK};">{t}</td></tr></table>')


def stat(big, small):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 24px;"><tr>'
            f'<td style="background:{NAVY};border-radius:10px;padding:20px 22px;">'
            f'<div style="{HFONT}font-size:30px;line-height:1.1;font-weight:700;color:#5eead4;">{big}</div>'
            f'<div style="{FONT}font-size:15px;line-height:1.5;color:#cbd5e1;margin-top:6px;">{small}</div></td></tr></table>')


def sign(lang):
    if lang == 'nl':
        return p('Vragen? Beantwoord deze mail, ik lees alles zelf.') + p('Groet,<br><strong>Ben Verschuur</strong><br><span style="color:%s;">Booming Venture</span>' % MUTED)
    return p('Questions? Just reply to this email, I read every message myself.') + p('Best,<br><strong>Ben Verschuur</strong><br><span style="color:%s;">Booming Venture</span>' % MUTED)


def shell(lang, preheader, body, marketing):
    kick = 'B2B-groei uit Google, LinkedIn en AI' if lang == 'nl' else 'B2B growth from Google, LinkedIn and AI'
    addr = 'Booming Venture · Breedveldsingel 1 · Rotterdam'
    if marketing:
        why = ('Je krijgt deze mail omdat je de Groeistrategiegids aanvroeg en tips per mail wilde ontvangen.' if lang == 'nl'
               else 'You get this email because you requested the Growth Strategy Guide and asked for tips by email.')
        unsub = (f'<a href="{{{{ unsubscribe }}}}" style="color:{MUTED};text-decoration:underline;">' + ('Afmelden' if lang == 'nl' else 'Unsubscribe') + '</a>')
        foot = f'{why}<br>{unsub} · {addr}'
    else:
        foot = addr
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting">
<title>Booming Venture</title></head>
<body style="margin:0;padding:0;background:{SOFT};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:transparent;">{preheader}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{SOFT};"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;">
<tr><td style="background:{NAVY};border-radius:12px 12px 0 0;padding:22px 28px;">
<div style="{HFONT}font-size:20px;font-weight:700;color:#ffffff;line-height:1.1;">Booming Venture</div>
<div style="{FONT}font-size:13px;color:#94a3b8;margin-top:4px;">{kick}</div></td></tr>
<tr><td style="height:4px;line-height:4px;font-size:0;background:#0f766e;background-image:linear-gradient(90deg,#0369a1,#0f766e);">&nbsp;</td></tr>
<tr><td style="background:#ffffff;border-radius:0 0 12px 12px;padding:32px 28px 12px;">
{body}
</td></tr>
<tr><td style="padding:20px 28px;{FONT}font-size:12px;line-height:1.6;color:{MUTED};text-align:center;">{foot}<br>
<a href="{URL[lang]['home']}" style="color:{MUTED};text-decoration:none;">boomingventure.com</a></td></tr>
</table></td></tr></table></body></html>'''


def u(lang, key, camp):
    return URL[lang][key] + UTM + camp


MAILS = []


def add(key, lang, name, subject, preheader, body, marketing=False):
    MAILS.append(dict(key=key, lang=lang, name=name, subject=subject, preheader=preheader,
                      html=shell(lang, preheader, body, marketing), marketing=marketing))


# ---------------------------------------------------------------- guide delivery (transactional)
add('guide', 'nl', 'BV NL 1 Groeigids levering', 'Je Groeistrategiegids staat klaar',
    'UNIFY Framework 2.0: groeien als B2B-bedrijf, gevonden in Google en AI.',
    h1('Hier is je gids')
    + p('Bedankt voor je aanvraag. De Groeistrategiegids (UNIFY Framework 2.0) staat voor je klaar. 18 pagina\'s, in gewoon Nederlands.')
    + btn('Download de gids (PDF)', PDF['nl'])
    + p('<strong>Wat erin staat</strong>', 'margin-bottom:10px;')
    + ul(['De vijf fasen van UNIFY, met GEO in elke fase',
          'Cijfers uit de B2B GEO Index: wat AI-assistenten gebruiken als ze bedrijven noemen',
          'De 25-puntencheck en een plan voor 30 dagen',
          'Een ROI-rekenhulp om zelf in te vullen'])
    + box('<strong>Tip:</strong> begin met hoofdstuk 2. Daar zie je in 10 stappen hoe je bedrijf in de antwoorden van ChatGPT, Claude, Gemini en Perplexity komt.')
    + sign('nl'))

add('guide', 'en', 'BV EN 1 Growth guide delivery', 'Your Growth Strategy Guide is ready',
    'UNIFY Framework 2.0: grow your B2B company, found in Google and AI.',
    h1('Here is your guide')
    + p('Thanks for your request. The Growth Strategy Guide (UNIFY Framework 2.0) is ready for you. 18 pages, in plain English.')
    + btn('Download the guide (PDF)', PDF['en'])
    + p('<strong>What is inside</strong>', 'margin-bottom:10px;')
    + ul(['The five phases of UNIFY, with GEO in every phase',
          'Figures from the B2B GEO Index: what AI assistants use when they name companies',
          'The 25-point check and a 30-day plan',
          'An ROI calculator to fill in yourself'])
    + box('<strong>Tip:</strong> start with chapter 2. It shows in 10 steps how your company gets into the answers of ChatGPT, Claude, Gemini and Perplexity.')
    + sign('en'))

# ---------------------------------------------------------------- day 3 (marketing)
add('day3', 'nl', 'BV NL 2 Groeigids dag 3 GEO-nulmeting', 'Noemt ChatGPT jouw bedrijf? Check het in 10 minuten',
    'Eén ding uit de gids om vandaag te doen: een GEO-nulmeting.',
    h1('Noemt AI jouw bedrijf?')
    + p('Een paar dagen geleden kreeg je de Groeistrategiegids. Vandaag één ding om meteen te doen: een GEO-nulmeting. Het kost je 10 minuten.')
    + ol(['Schrijf 5 vragen op die een inkoper in jouw markt stelt. Bijvoorbeeld: <em>"Welke IT-dienstverleners in Nederland zijn goed in maatwerksoftware?"</em>',
          'Stel ze aan ChatGPT, Claude, Gemini en Perplexity.',
          'Noteer welke bedrijven genoemd worden, en welke bronnen erbij staan.'])
    + stat('98 en 0 van 12', 'Centric heeft een websitescore van 98, maar werd in geen van de 12 AI-antwoorden genoemd. Een goede website alleen is niet genoeg. Bron: B2B GEO Index, december 2026.')
    + p('Wil je weten of AI-crawlers jouw website goed kunnen lezen? Doe de gratis AI-check. Je ziet in 30 seconden je score, en het verschil met de koploper in je sector.')
    + btn('Doe de gratis AI-check', u('nl', 'check', 'groeigids-nl-dag3'), TEAL)
    + sign('nl'), marketing=True)

add('day3', 'en', 'BV EN 2 Growth guide day 3 GEO baseline', 'Does ChatGPT name your company? Check it in 10 minutes',
    'One thing from the guide to do today: a GEO baseline.',
    h1('Does AI name your company?')
    + p('A few days ago you got the Growth Strategy Guide. Here is one thing to do today: a GEO baseline. It takes 10 minutes.')
    + ol(['Write down 5 questions a buyer in your market asks. For example: <em>"Which IT service providers are good at custom software?"</em>',
          'Ask them to ChatGPT, Claude, Gemini and Perplexity.',
          'Note which companies get named, and which sources are listed.'])
    + stat('98 and 0 of 12', 'Centric has a website score of 98, but was named in none of the 12 AI answers. A good website alone is not enough. Source: B2B GEO Index, December 2026.')
    + p('Want to know if AI crawlers can read your website well? Run the free AI visibility check. You get your score in 30 seconds, and your gap to the leader in your sector.')
    + btn('Run the free AI check', u('en', 'check', 'growth-guide-en-day3'), TEAL)
    + sign('en'), marketing=True)

# ---------------------------------------------------------------- day 7 (marketing)
add('day7', 'nl', 'BV NL 3 Groeigids dag 7 GEO Index en Quickscan', 'Wie noemt AI in jouw sector?',
    'Taal telt: 74% tegen 7%. En waar zit jouw snelste groei?',
    h1('Wie noemt AI in jouw sector?')
    + p('Elke maand meten we in de B2B GEO Index hoe vaak ChatGPT, Claude, Gemini en Perplexity 400 B2B-bedrijven noemen, in 20 sectoren.')
    + stat('74% tegen 7%', 'Stel AI een koopvraag in het Nederlands en 74% van de genoemde bedrijven uit de index is Nederlands. In het Engels is dat 7%. Verkoop je ook buiten Nederland? Dan heb je echt een Engelse versie nodig.')
    + p('Per sector zie je wie AI noemt en welke bronnen het gebruikt, zoals consultancy.nl bij adviesbureaus en juristenblog.nl bij advocaten.')
    + btn('Bekijk jouw sector', u('nl', 'index', 'groeigids-nl-dag7'))
    + box('<strong>Waar zit jouw snelste groei?</strong><br>In de gratis Boardroom Quickscan kijk ik 15 minuten met je mee naar Google, LinkedIn en AI. Je hoort waar groei weglekt en wat je als eerste aanpakt.')
    + btn('Vraag de Boardroom Quickscan aan', u('nl', 'qs', 'groeigids-nl-dag7'), TEAL)
    + p('Dit was de laatste mail uit deze reeks.', f'color:{MUTED};font-size:14px;')
    + sign('nl'), marketing=True)

add('day7', 'en', 'BV EN 3 Growth guide day 7 GEO Index and Quickscan', 'Who does AI name in your sector?',
    'Language matters: 74% vs 7%. And where is your fastest growth?',
    h1('Who does AI name in your sector?')
    + p('Every month the B2B GEO Index measures how often ChatGPT, Claude, Gemini and Perplexity name 400 B2B companies, across 20 sectors.')
    + stat('94 of 100', 'Atlassian tops the international list, followed by Cloudflare and HubSpot (91). All three pair a website score of 96 or higher with a mention in every AI answer. Source: B2B GEO Index, December 2026.')
    + p('For each sector you see who AI names and which sources it relies on, from directories to trade media.')
    + btn('See your sector', u('en', 'index', 'growth-guide-en-day7'))
    + box('<strong>Where is your fastest growth?</strong><br>In the free Boardroom Quickscan I spend 15 minutes with you on Google, LinkedIn and AI. You learn where growth leaks away and what to fix first.')
    + btn('Request the Boardroom Quickscan', u('en', 'qs', 'growth-guide-en-day7'), TEAL)
    + p('This was the last email in this series.', f'color:{MUTED};font-size:14px;')
    + sign('en'), marketing=True)

# ---------------------------------------------------------------- newsletter welcome (transactional)
add('newsletter', 'nl', 'BV NL Nieuwsbrief welkom', 'Welkom bij de nieuwsbrief van Booming Venture',
    'Nieuwe cijfers uit de B2B GEO Index en praktische tips voor B2B-groei.',
    h1('Welkom, je staat op de lijst')
    + p('Bedankt voor je aanmelding. Je krijgt van ons nieuwe cijfers uit de B2B GEO Index en praktische tips om als B2B-bedrijf meer klanten te halen uit Google, LinkedIn en AI.')
    + p('<strong>Alvast beginnen?</strong>', 'margin-bottom:10px;')
    + ul([f'<a href="{u("nl","check","nieuwsbrief-nl-welkom")}" style="color:{SKY};">Gratis AI-check</a>: hoe goed kan AI jouw website lezen?',
          f'<a href="{u("nl","index","nieuwsbrief-nl-welkom")}" style="color:{SKY};">B2B GEO Index</a>: wie AI noemt in jouw sector',
          f'<a href="{PDF["nl"]}" style="color:{SKY};">Groeistrategiegids (PDF)</a>: het UNIFY Framework 2.0 in 18 pagina\'s'])
    + p('Geen zin meer in onze mails? Onderaan elke nieuwsbrief kun je je met één klik afmelden.', f'color:{MUTED};font-size:14px;')
    + sign('nl'))

add('newsletter', 'en', 'BV EN Newsletter welcome', 'Welcome to the Booming Venture newsletter',
    'New figures from the B2B GEO Index and practical tips for B2B growth.',
    h1('Welcome, you are on the list')
    + p('Thanks for signing up. You will get new figures from the B2B GEO Index and practical tips to win more B2B clients from Google, LinkedIn and AI.')
    + p('<strong>Want to start now?</strong>', 'margin-bottom:10px;')
    + ul([f'<a href="{u("en","check","newsletter-en-welcome")}" style="color:{SKY};">Free AI visibility check</a>: how well can AI read your website?',
          f'<a href="{u("en","index","newsletter-en-welcome")}" style="color:{SKY};">B2B GEO Index</a>: who AI names in your sector',
          f'<a href="{PDF["en"]}" style="color:{SKY};">Growth Strategy Guide (PDF)</a>: the UNIFY Framework 2.0 in 18 pages'])
    + p('Had enough of our emails? Every newsletter has a one-click unsubscribe link at the bottom.', f'color:{MUTED};font-size:14px;')
    + sign('en'))

# ---------------------------------------------------------------- contact / quickscan confirmation (transactional)
add('contact', 'nl', 'BV NL Contact bevestiging', 'We hebben je bericht ontvangen',
    'Je hoort binnen 1 werkdag van ons.',
    h1('Bedankt voor je bericht')
    + p('We hebben je bericht ontvangen. Je hoort binnen 1 werkdag van ons. Is het dringend? Beantwoord dan deze mail.')
    + p('<strong>Ondertussen handig</strong>', 'margin-bottom:10px;')
    + ul([f'<a href="{u("nl","check","contact-nl")}" style="color:{SKY};">Gratis AI-check</a>: je websitescore in 30 seconden',
          f'<a href="{u("nl","index","contact-nl")}" style="color:{SKY};">B2B GEO Index</a>: wie AI noemt in jouw sector'])
    + sign('nl'))

add('contact', 'en', 'BV EN Contact confirmation', 'We received your message',
    'You will hear from us within 1 business day.',
    h1('Thanks for your message')
    + p('We received your message. You will hear from us within 1 business day. Is it urgent? Just reply to this email.')
    + p('<strong>Useful in the meantime</strong>', 'margin-bottom:10px;')
    + ul([f'<a href="{u("en","check","contact-en")}" style="color:{SKY};">Free AI visibility check</a>: your website score in 30 seconds',
          f'<a href="{u("en","index","contact-en")}" style="color:{SKY};">B2B GEO Index</a>: who AI names in your sector'])
    + sign('en'))

if __name__ == '__main__':
    import os
    os.makedirs('out', exist_ok=True)
    for m in MAILS:
        fn = f"out/{m['lang']}-{m['key']}.html"
        open(fn, 'w', encoding='utf-8').write(m['html'])
    json.dump([{k: v for k, v in m.items()} for m in MAILS], open('out/mails.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    bad = [m['name'] for m in MAILS if '—' in m['html'] or '–' in m['html']]
    print(len(MAILS), 'mails; dashes in', bad)
