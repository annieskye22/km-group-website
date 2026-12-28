"""Build the static KM Group website from its company and editorial content."""
from html import escape
from pathlib import Path
from urllib.parse import quote

OUT = Path(__file__).resolve().parent / 'dist'
EMAIL = 'info@kmgroupltd.ng'
ADDRESS = '131 Onitsha–Owerri Expressway, Ihiala, Anambra State, Nigeria'
ICONS = {
    'grid': '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="3" width="6" height="6" rx="1"/><rect x="3" y="15" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/>',
    'truck': '<path d="M2 5h12v12H2zM14 9h4l4 5v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    'pin': '<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.4"/>',
    'fuel': '<path d="M3 21h12M5 20V4h9v16M6 10h7M17 5l4 4v8a2 2 0 0 1-4 0v-3a2 2 0 0 0-3-2"/>',
    'box': '<path d="m12 2 9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10M7 5l9 5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
    'close':'<path d="m6 6 12 12M18 6 6 18"/>',
    'chevron':'<path d="m6 9 6 6 6-6"/>',
    'image':'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="m4 17 5-5 4 4 3-3 5 5"/><circle cx="15" cy="8" r="1"/>',
    'expand':'<path d="M8 3H3v5M16 3h5v5M3 16v5h5M21 16v5h-5"/>',
    'phone':'<path d="M6 3h3l2 5-3 2a17 17 0 0 0 6 6l2-3 5 2v3a3 3 0 0 1-3 3C10 20 4 14 3 6a3 3 0 0 1 3-3Z"/>',
}
def icon(name):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</svg>'
def eyebrow(label):
    return f'<div class="eyebrow"><i aria-hidden="true"></i>{escape(label)}</div>'
def img(name, alt, cls='', eager=False):
    return f'<img src="assets/{name}.webp" alt="{escape(alt)}" class="{cls}" loading="{"eager" if eager else "lazy"}" decoding="async">'
def btn(text, href, cls='primary', glyph=''):
    return f'<a class="btn {cls}" href="{href}">{icon(glyph) if glyph else ""}{escape(text)}</a>'
def wordmark():
    return '<a class="brand" href="index.html" aria-label="KM Group homepage"><img src="assets/km-mark.png" alt="" width="47" height="41"><span><b>KM GROUP</b><small>KEN MADUAKOR GROUP LTD</small></span></a>'

# The original group website supplies these business descriptions and archived figures.
sectors = [
    dict(url='oil-gas', name='Oil & Gas', label='Energy', photo='km-station', alt='Roadside KM Oil & Gas sign beside the station pumps', desc='Fuel retail and lubricants for motorists and businesses across Nigeria.', text='KM Oil & Gas operates in Nigeria’s downstream petroleum sector as an independent marketer. Its stations distribute petrol, kerosene, and automotive gas oil. The business also supplies lubricants for vehicles and mechanical systems.',detail='Fuel station network'),
    dict(url='haulage', name='Haulage & Logistics', label='Transport', photo='gallery-fleet', alt='White KM-branded haulage trucks parked in a row', desc='Road transport connecting warehouses, retail outlets, and filling stations.', text='KM Haulage Services moves Nigerian Breweries products from warehouses to customers and delivers petroleum products to the group’s filling stations. Its transport offices coordinate drivers, vehicles, and deliveries across the country.',detail='Fleet operations'),
    dict(url='nbl', name='Beverage Distribution', label='Distribution', photo='brewery-archive', alt='Archived photograph of Ichie Kenneth Maduakor with a Nigerian Breweries marketing manager', desc='A major distributor for Nigerian Breweries Plc, serving customers across eastern Nigeria.', text='Ken Maduakor Group is a major distributor for Nigerian Breweries Plc. With a particular focus on eastern Nigeria, the group brings products to market through its warehouses and haulage network.',detail='Distribution network'),
    dict(url='motorcycle-parts', name='Sayan Motorcycles', label='Manufacturing', photo='motorcycles', alt='Sayan motorcycles lined up for sale', desc='Motorcycles and automotive parts manufactured for Nigerian roads.', text='Sayan manufactures motorcycles and automobile parts in Nigeria. The brand designs for local road conditions and provides service outlets where customers can enquire about products, parts, and purchases.',detail='Motorcycles & parts'),
    dict(url='linken', name='Linken Table Water', label='Consumer goods', photo='linken-water', alt='Original Linken table water packaging', desc='Treated drinking water bottled under the group’s Linken brand.', text='Linken Table Water produces treated, packaged drinking water for everyday use. Water treatment, bottling, and staff training form part of its production process.',detail='Packaged water'),
    dict(url='real-estate', name='KM Real Estate', label='Property', photo='property', alt='Lagos cityscape overlooking Civic Towers', desc='A property portfolio spanning at least ten Nigerian states.', text='The group’s real estate subsidiary holds properties across Nigeria. The company profile records a portfolio spanning at least ten states. The head office handles enquiries about the property business.',detail='Property portfolio'),
]
S = {s['url']:s for s in sectors}
group_links=[('Group overview','about-kmgroup'),('Board of directors','board-of-directors'),('Management team','management-team')]
media_links=[('Gallery','portfolio'),('Awards','km-awards'),('News archive','blog')]
def links(items):
    return ''.join(f'<a href="{url}.html">{escape(name)}</a>' for name,url in items)
def nav_item(name,page,active):
    return f'<a class="nav-link {"active" if active else ""}" {"aria-current=page" if active else ""} href="{page}.html">{name}</a>'
def dropdown(name, items, active):
    return f'<details class="nav-drop {"active" if active else ""}"><summary>{name}{icon("chevron")}</summary><div class="drop-panel">{links(items)}</div></details>'
def header(page):
    nav=nav_item('Home','index',page=='index')
    nav+=dropdown('Our group',group_links,page in {p for _,p in group_links}|{'kmgroup-md','kmgroup-gm'})
    nav+=dropdown('Businesses',[('All businesses','businesses')]+[(s['name'],s['url']) for s in sectors],page in S or page=='businesses')
    nav+=dropdown('Media',media_links,page in {p for _,p in media_links})
    nav+=nav_item('Careers','km-careers',page=='km-careers')
    return f'''<a href="#main" class="skip">Skip to content</a><header class="site-head"><div class="wrap head-row">{wordmark()}
    <button class="menu-btn" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="main-nav"><span class="hamburger" aria-hidden="true"><i></i><i></i><i></i></span></button>
    <nav id="main-nav" aria-label="Main navigation">{nav}{btn('Contact us','contact.html','nav-contact')}</nav></div></header>'''
def footer():
    return f'''<footer><div class="wrap"><div class="foot-grid"><div>{wordmark()}<p>131 Onitsha–Owerri Expressway<br>Ihiala, Anambra State, Nigeria</p></div>
    <div><h3>Company</h3>{links(group_links+[('Careers','km-careers')])}</div><div><h3>Explore</h3>{links([('Our businesses','businesses')]+media_links)}</div>
    <div><h3>Get in touch</h3><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+2347034056877">+234 703 405 6877</a><a href="tel:+2348165219336">+234 816 521 9336</a></div></div>
    <div class="foot-base"><span>© Ken Maduakor Group Limited</span><a href="#top">Back to top</a></div></div></footer>'''
def page(url,title,description,body,extra=''):
    OUT.joinpath(url+'.html').write_text(f'''<!doctype html><html lang="en-NG"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="theme-color" content="#101e30"><title>{escape(title)} | Ken Maduakor Group</title><meta name="description" content="{escape(description)}">
    <link rel="icon" href="assets/km-mark.png"><link rel="preload" href="assets/dm-sans-bold.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="style.css">{extra}
    <script src="site.js" defer></script></head><body id="top">{header(url)}<main id="main">{body}</main>{footer()}</body></html>''')
def stats():
    items=[('06','','Business divisions'),('500','+','Trucks in the fleet'),('15','','States with fuel outlets'),('10','+','States with properties')]
    return '<section class="stats" aria-label="Figures from the group profile"><div class="wrap stats-row">'+''.join(f'<div><strong>{v}<em>{add}</em></strong><span>{name}</span></div>' for v,add,name in items)+'</div></section>'
def cards(items):
    return '<div class="cards">'+''.join(f'''<a class="sector-card" href="{s['url']}.html"><div class="card-img">{img(s['photo'],s['alt'])}</div><div class="card-body"><span class="type">{s['label']}</span><h3>{s['name']}</h3><p>{s['desc']}</p></div></a>''' for s in items)+'</div>'
def contact_band():
    return f'''<section class="contact-band"><div class="wrap"><div>{eyebrow("Partnerships")}<h2>Work with KM Group.</h2></div>{btn("Partner with us","contact.html?topic=Partnership","light","mail")}</div></section>'''
def inner_hero(kicker,title,desc,image='',alt=''):
    return f'''<section class="inner-hero {'with-image' if image else ''}"><div class="wrap inner-grid"><div>{eyebrow(kicker)}<h1>{escape(title)}</h1><p>{escape(desc)}</p></div>{img(image,alt,'inner-photo',True) if image else ''}</div></section>'''
def heading(kicker,title,text=''):
    return f'<div class="section-title">{eyebrow(kicker)}<h2>{escape(title)}</h2>{f"<p>{escape(text)}</p>" if text else ""}</div>'
def breadcrumb(parent, url, current):
    return f'<nav class="wrap crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="{url}.html">{escape(parent)}</a><span>/</span><b>{escape(current)}</b></nav>'

slides = [
    ('gallery-onitsha', 'KM Oil & Gas forecourt', 'oil-gas'),
    ('km-station', 'KM Oil & Gas retail station', 'oil-gas'),
    ('gallery-fleet', 'KM Haulage fleet', 'haulage'),
]
slide_images = ''.join(
    f'<img class="feature-photo {"current" if i==0 else ""}" src="assets/{file}.webp" alt="" {"fetchpriority=high" if i==0 else ""}>'
    for i,(file,_,_) in enumerate(slides)
)
slide_buttons = ''.join(
    f'<button aria-label="Show {escape(label)}" aria-pressed="{"true" if i==0 else "false"}" data-label="{escape(label)}" data-url="{url}.html"><i></i></button>'
    for i,(_,label,url) in enumerate(slides)
)
hero=f'''<section class="hero energy-hero" aria-label="KM Oil & Gas and haulage">
<div class="hero-photo" aria-hidden="true">{slide_images}</div><div class="hero-shade"></div>
<div class="wrap hero-layout"><div class="hero-content">{eyebrow("KEN MADUAKOR GROUP LIMITED")}<h1>Fuel for the<br>road ahead<span>.</span></h1>
<p>From petrol at the pump to the oil in your engine, KM Group supplies the fuels and lubricants that keep Nigeria moving.</p>
<div class="hero-actions">{btn("Explore oil & gas","oil-gas.html","primary")}{btn("All businesses","businesses.html","ghost")}</div></div>
<div class="hero-foot"><div class="slide-controls" role="group" aria-label="Featured photos"><span id="slide-count" aria-hidden="true">01 <small>/ 03</small></span>
{slide_buttons}<button type="button" id="rotation" aria-label="Pause slideshow"><span aria-hidden="true">Ⅱ</span></button></div>
<a id="feature-link" href="oil-gas.html"><small>In focus</small><span id="feature-name">KM Oil &amp; Gas forecourt</span></a></div></div></section>'''
home=hero+stats()+f'''<section class="wrap block" id="businesses"><div class="section-head">{heading("Our portfolio","Our businesses.")}{btn("View all six businesses","businesses.html","outline","grid")}</div>{cards(sectors[:3])}</section>
<section class="story"><div class="wrap split"><div class="story-image">{img('km-station','KM Group filling station in Nigeria')}</div><div>{heading("Our story","Built in Anambra. Serving Nigeria.")}<p>Ken Maduakor Group is an indigenous Nigerian company based in Ihiala. Our businesses connect the fuel and goods people need with the places they live and work.</p>{btn("Meet the group","about-kmgroup.html","navy")}</div></div></section>'''+contact_band()
page('index','Home','Explore the six businesses of Ken Maduakor Group, an indigenous Nigerian company based in Anambra State.',home,'<link rel="preload" href="assets/gallery-onitsha.webp" as="image">')

page('businesses','Our businesses','Browse the six businesses of Ken Maduakor Group.',inner_hero('Our portfolio','Our businesses.','Six divisions connect energy, transport, trade, manufacturing, and property across Nigeria.')+f'<section class="wrap block">{cards(sectors)}</section>'+contact_band())
group=inner_hero('Company overview','Our group.','Ken Maduakor Group Limited is an indigenous Nigerian business group headquartered in Ihiala, Anambra State.','km-station','KM Group filling station')+stats()
group+=f'''<section class="wrap block prose-grid">{heading('About KM Group','From Ihiala, across Nigeria.')}<div class="prose"><p>Founded by Ichie Kenneth Maduakor, the group grew through investment in petroleum marketing, transport, and trade. Its businesses now range from Sayan motorcycles and automotive parts to Linken table water and real estate.</p><p>The divisions work together. The haulage business keeps the group’s fuel stations supplied and carries Nigerian Breweries products from warehouses to customers.</p><p class="note">The operating figures shown here come from KM Group’s published company profile.</p></div></section>
<section class="soft"><div class="wrap block two-text"><article>{eyebrow('Our vision')}<h2>Enterprise in Africa.</h2><p>To earn a reputation across Africa for the quality of our services and our contribution to entrepreneurship.</p></article><article>{eyebrow('Our mission')}<h2>People with expertise.</h2><p>To develop skilled professionals who can meet customers’ needs and contribute to the economies of Nigeria and Africa.</p></article></div></section>
<section class="wrap block">{heading('People','Group leadership.')}<div class="link-list">{links(group_links[1:])}</div></section>'''+contact_band()
page('about-kmgroup','About the group','The story, mission, vision, and leadership of Ken Maduakor Group.',group)

products = [
    ('km-motor-oil', 'KM motor oil', '1, 4 and 5 litres'),
    ('km-diesel-oil', 'SAE 40 diesel engine oil', '25 litres'),
    ('km-transmission-fluid', 'Dexron III D transmission fluid', '1 and 4 litres'),
]
lightbox=f'<dialog id="lightbox" aria-labelledby="light-caption"><button class="close-light" aria-label="Close image">{icon("close")}</button><img id="light-img" alt=""><p id="light-caption"></p></dialog>'

def photo_figure(photo, caption, category='', subtitle=''):
    image_path = f'assets/{photo}.webp'
    caption = escape(caption)
    category_attr = f' data-category="{escape(category)}"' if category else ''
    return (f'<figure{category_attr}><button type="button" class="gallery-photo" '
            f'data-image="{image_path}" data-caption="{caption}" aria-label="Enlarge {caption}">'
            f'<img src="{image_path}" alt="" loading="lazy" decoding="async"><span>{icon("expand")}</span></button>'
            f'<figcaption>{caption}'+(f'<small>{escape(subtitle)}</small>' if subtitle else '')+'</figcaption></figure>')

station_names=['Onitsha','Mgbidi','Ihiala','Uptown Ihiala','Nnobi Road','Nnewi','Igwe Orizu Road','Uli']
for s in sectors:
    body=breadcrumb('Businesses','businesses',s['name'])+inner_hero(s['label'],s['name']+'.',s['desc'],s['photo'],s['alt'])
    body+=f'''<section class="wrap block prose-grid">{heading('Business profile',s['detail']+'.')}<div class="prose"><p>{s['text']}</p>{btn('Contact this business','contact.html?topic='+quote(s['name']),'outline','mail')}</div></section>'''
    if s['url']=='oil-gas':
        product_grid=''.join(photo_figure(photo,label,subtitle=size) for photo,label,size in products)
        body+=f'<section class="wrap product-section" id="lubricants">{heading("KM Lubricants","Oils & fluids.")}<div class="gallery product-grid">{product_grid}</div></section>'+lightbox
        body+=f'''<section class="soft"><div class="wrap block">{heading('Retail locations','Our stations.','Locations listed in the company’s station directory.')}<div class="station-grid">'''+''.join(f'<article>{img("station-"+str(i),n+" fuel station")}<h3>{n}</h3></article>' for i,n in enumerate(station_names,1))+f'</div>{btn("Call the station manager","tel:+2348064275267","outline","phone")}</div></section>'
    if s['url']=='nbl':
        body+=f'<section class="soft"><div class="wrap split"><div class="story-image">{img("distributors-award-2017","Trophy presentation at the 2017 Distributors Award")}</div><div>{heading("Nigerian Breweries","Distribution awards.")}<p>KM Group’s distribution archive includes the 2017 Nigerian Breweries Distributors Award.</p>{btn("View the awards","km-awards.html","outline")}</div></div></section>'
    page(s['url'],s['name'],s['desc'],body+contact_band())

director=('Ichie Kenneth Maduakor','CEO and Chairman','A native of Azia in Ihiala, Anambra State, Ichie Kenneth Maduakor founded the group and led its growth across petroleum, trade, and manufacturing. Through the KM Foundation, he has supported emerging entrepreneurs and community initiatives.','kmgroup-md')
manager=('Engr. Monday Morgan Chukwu','General Manager','A chemical engineer, Monday Morgan Chukwu joined KM Oil & Gas in 2008 as a stations manager. His work with the group has included team development, project management, budgeting, and business planning.','kmgroup-gm')
def person(p,show_image=False,profile=True):
    name,role,bio,url=p
    return f'<article class="person">{img("kenneth-maduakor","Ichie Kenneth Maduakor") if show_image else ""}<div>{eyebrow(role)}<h2>{name}</h2><p>{bio}</p>{btn("Read profile",url+".html","outline") if profile else ""}</div></article>'
page('board-of-directors','Board of directors','Chairmanship of the KM Group board.',inner_hero('Our group','Board of directors.','The leadership behind the group’s business and community investments.')+'<section class="wrap block">'+person(director,True)+'</section>')
page('management-team','Management team','Management and operational roles at KM Group.',inner_hero('Our group','Management team.','Meet the team behind the group’s day-to-day operations.')+'<section class="wrap block">'+person(manager)+'<div class="plain-row"><h3>Account Officer</h3><p>For accounts enquiries, contact the group office.</p>'+btn('Contact the office','contact.html','outline')+'</div></section>')
for p in (director,manager):
    page(p[3],p[0],p[1]+' at Ken Maduakor Group.',breadcrumb('Our group','about-kmgroup',p[1])+inner_hero('Leadership',p[0],p[1]+', Ken Maduakor Group Limited.')+'<section class="wrap block profile">'+(img('kenneth-maduakor',p[0]) if p==director else '')+'<div class="prose"><p>'+p[2]+'</p>'+btn('Return to group overview','about-kmgroup.html','outline')+'</div></section>')

awards=[
    ('2018','Amicus Centre of Justice','Community Development and Entrepreneurship Award'),
    ('2017','Nigerian Breweries','Distributor Award'),
    ('2017','Concerned Citizens Merit Award','Human Capital Development'),
    ('2016','Nigerian Breweries','Distributor Award'),
    ('2015','Nigerian Breweries','Top Distributor Award'),
    ('2015','Rotary Club of Nnewi, District 9140','Community Service Award'),
    ('2014','Fidelity Bank Plc','Distinguished Customer Award'),
    ('2014','University of Nigeria Students’ Bar Association','Leadership Award'),
    ('','Catholic Diocese of Nnewi','Merit Award'),
    ('','Nigerian Breweries Plc','Best Credit Rating Award'),
    ('','National Union of Anambra State Students','Philanthropist of the Year Award')]
award_rows=''.join(f'<li><span class="year">{year}</span><div><h3>{name}</h3><p>{award}</p></div></li>' for year,name,award in awards)
page('km-awards','Awards','Business and community awards in the KM Group archive.',inner_hero('Recognition','Awards.','Recognition for distribution, entrepreneurship, and community service.','distributors-award-2017','Trophy presentation at the 2017 Distributors Award')+f'<section class="wrap block prose-grid">{heading("Group archive","Awards & honours.")}<ul class="award-list">{award_rows}</ul></section>')

gallery = [
    ('km-station','KM Oil & Gas roadside station','Operations'),
    ('gallery-onitsha','KM Oil & Gas forecourt','Operations'),
    ('gallery-fleet','KM Haulage fleet','Operations'),
    *((photo,label,'Lubricants') for photo,label,_ in products),
    ('lubricants-gathering','Group photograph at a KM Lubricants gathering','People'),
    ('lubricants-gathering-outdoors','Guests outside the KM Lubricants gathering','People'),
    ('brewery-archive','Ichie Kenneth Maduakor with a Nigerian Breweries marketing manager','Archive'),
    ('distributors-award-2017','2017 Distributors Award presentation','Awards'),
    ('award-2017','Nigerian Breweries trophy presentation','Awards'),
    ('gallery-mgbidi','Mgbidi Station','Operations'),
]
filters=''.join(f'<button data-filter="{x}" aria-pressed="{"true" if x=="All" else "false"}">{x}</button>' for x in ['All','Operations','Lubricants','People','Awards','Archive'])
figures=''.join(photo_figure(*item) for item in gallery)
page('portfolio','Gallery','Photographs of KM Group stations, fleet, lubricants, people and awards.',inner_hero('Media archive','Gallery.','Explore the stations, vehicles, products, and people behind the group.')+f'<section class="wrap block gallery-section"><div class="filters" role="group" aria-label="Filter photographs">{filters}</div><div class="gallery">{figures}</div></section>'+lightbox)
page('blog','News archive','Group announcements and archived milestones.',inner_hero('Media','News archive.','Group announcements and milestones from the company archive.')+f'''<section class="wrap block">{heading("Company archive","Group updates.")}<div class="news-list"><article><span class="year">2021</span><div><h3>KM Lubricants and Plastic recruitment</h3><p>The archived recruitment notice lists the production, sales, and administrative roles advertised in Onitsha.</p>{btn("Read archived notice","km-careers.html#notice","outline")}</div></article><article><span class="year">2018</span><div><h3>Community development and entrepreneurship award</h3><p>The Amicus Centre of Justice recognised the group’s contribution to its host communities.</p>{btn("View award record","km-awards.html","outline")}</div></article></div></section>''')

jobs=[('Factory Accountant','B.Sc. or HND and at least three years of relevant lubricants industry experience.'),('Accounting Officer','B.Sc. or HND and one to two years of experience.'),('Admin Officer','B.Sc. or HND and two to three years of experience.'),('Store Officer','At least an OND and two to three years of experience.'),('Marketing Manager','B.Sc. or HND and at least three years of hands-on lubricants industry experience.'),('Sales Representative, East and Lagos','B.Sc. or HND, two years of lubricants sales experience, and a verifiable customer base.'),('Operations Officer','WASSCE or OND, with experience in logistics and operations.'),('Boiler Operator','WASSCE or OND and experience operating a steam boiler.'),('Production Supervisors','Lubes: WASSCE, OND, or HND and one to two years of relevant experience. Plastics: WASSCE or OND and one to two years of experience.'),('Factory Workers','WASSCE.')]
page('km-careers','Careers','Careers enquiries and archived vacancies from Ken Maduakor Group.',inner_hero('Work with us','Careers.','Contact the group office to enquire about opportunities across our businesses.')+f'''<section class="wrap block prose-grid">{heading("Recruitment archive","KM Lubricants and Plastic.")}<div class="prose" id="notice"><span class="type">Applications closed · 30 May 2021</span><p>The Onitsha operation advertised roles in plastics and lubricant production, accounting, sales, and logistics.</p><details class="job-details"><summary>View archived roles and requirements {icon("chevron")}</summary><dl>'''+''.join(f'<dt>{j}</dt><dd>{r}</dd>' for j,r in jobs)+'</dl></details>'+btn('Make a careers enquiry','contact.html?topic=Careers','navy','mail')+'</div></section>')

options=['General enquiry','Partnership']+[s['name'] for s in sectors]+['Careers']
contact=f'''<section class="wrap block contact-layout"><div>{heading("Head office","Contact details.")}<div class="contact-item">{icon("pin")}<div><b>Visit the office</b><p>{ADDRESS}<br>Opposite Ihiala Divisional Police Station</p></div></div>
<div class="contact-item">{icon("phone")}<div><b>Call us</b><a href="tel:+2347034056877">+234 703 405 6877</a><a href="tel:+2348165219336">+234 816 521 9336</a></div></div>
<div class="contact-item">{icon("mail")}<div><b>Email us</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></div></div>
<form id="enquiry" action="mailto:{EMAIL}" method="get"><h2>Write an enquiry.</h2><p>Prepare your message here, then send it from your email app.</p><div class="form-grid"><label>Your name<input required name="name" autocomplete="name"></label><label>Email address<input required type="email" name="email" autocomplete="email"></label></div>
<label>Subject<select name="topic">{''.join(f'<option>{escape(o)}</option>' for o in options)}</select></label><label>Message<textarea name="message" rows="5" required></textarea></label>
<button class="btn primary" type="submit">{icon('mail')}Open email draft</button><p id="draft-status" role="status"></p></form></section>'''
page('contact','Contact us','Contact the head office in Ihiala for business, careers, and partnership enquiries.',inner_hero('Contact','Get in touch.','For business enquiries, partnerships, or a conversation with our team in Anambra.')+contact)
