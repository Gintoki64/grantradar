from datetime import date, timedelta
from html import escape
from json import dumps, loads
from os import makedirs
from os.path import exists
from re import sub
from shutil import copy, rmtree
from sys import argv
from time import sleep
from unicodedata import normalize
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = 'https://www.infosubvenciones.es/bdnstrans/api/'
BDNS = 'https://www.infosubvenciones.es/bdnstrans/GE/es/convocatorias/'
SITE = 'https://jcarlosroldan.github.io/grantradar/'
BUSINESSES = 3
DAYS = int(argv[1]) if len(argv) > 1 else 60
TODAY = date.today()
ALL_BENEFICIARIES = {'Gran empresa', 'Personas físicas que no desarrollan actividad económica', 'Personas jurídicas que no desarrollan actividad económica', 'Pyme y personas físicas que desarrollan actividad económica'}
SMALL_WORDS ={'a', 'al', 'de', 'del', 'e', 'el', 'en', 'i', 'la', 'las', 'los', 'o', 'para', 'por', 'y'}

def main():
	grants = sorted((parse(detail(item['numeroConvocatoria'])) for item in search_recent()), key=lambda grant: (not grant['open'], grant['deadline'] or '9999', grant['code']))
	rmtree('docs', ignore_errors=True)
	makedirs('docs/ayuda')
	makedirs('docs/region')
	makedirs('docs/sector')
	makedirs('docs/font')
	for name in ('bricolage.woff2', 'geist.woff2'):
		copy('font/' + name, 'docs/font/' + name)
	copy('style.css', 'docs/style.css')
	copy('filter.js', 'docs/filter.js')
	listed = [grant for grant in grants if for_businesses(grant)]
	regions = group(listed, 'regions')
	sectors = group(listed, 'sectors')
	paths = ['']
	write('index.html', page('Ayudas y subvenciones abiertas para autónomos y pymes', 'Las convocatorias de ayudas para autónomos y pymes con el plazo abierto, publicadas en la BDNS en los últimos %d días, con plazo, importe y enlace oficial, actualizadas cada día.' % DAYS, '', home(listed, regions, sectors)))
	for grant in grants:
		path = 'ayuda/%s.html' % grant['slug']
		if for_businesses(grant):
			paths.append(path)
		write(path, page(grant['title'], describe(grant), '../', grant_body(grant), index=for_businesses(grant)))
	for folder, groups, label in (('region', regions, 'en %s'), ('sector', sectors, 'de %s')):
		for name, members in groups.items():
			paths.append('%s/%s.html' % (folder, slugify(name)))
			write(paths[-1], page('Ayudas para autónomos y pymes %s' % label % name, '%d convocatorias de ayudas para autónomos y pymes %s publicadas en la BDNS, con plazo e importe.' % (len(members), label % name), '../', listing('Ayudas %s' % label % name, members, '../')))
	write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % '\n'.join('<url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (SITE, path, TODAY) for path in paths))
	write('robots.txt', 'User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % SITE)
	write('.nojekyll', '')
	print('%d grants, %d pages' % (len(grants), len(paths)))

def search_recent():
	page_number = 0
	while True:
		result = api('convocatorias/busqueda', vpd='GE', page=page_number, pageSize=100, tiposBeneficiario=BUSINESSES, fechaDesde=(TODAY - timedelta(DAYS)).strftime('%d/%m/%Y'), order='fechaRecepcion', direccion='desc')
		yield from result['content']
		if result['last']:
			return
		page_number += 1

def detail(code):
	path = 'cache/%s.json' % code
	if not exists(path) or loads(open(path).read()).get('fetched') != str(TODAY) and loads(open(path).read())['abierto']:
		makedirs('cache', exist_ok=True)
		open(path, 'w').write(dumps(api('convocatorias', vpd='GE', numConv=code) | {'fetched': str(TODAY)}, ensure_ascii=False))
		sleep(.3)
	return loads(open(path).read())

def api(endpoint, **params):
	for attempt in range(5):
		try:
			return loads(urlopen(Request('%s%s?%s' % (API, endpoint, urlencode(params)), headers={'User-Agent': 'GrantRadar'}), timeout=60).read())
		except OSError:
			if attempt == 4:
				raise
			sleep(10 * (attempt + 1))

def parse(raw):
	title = tidy(raw['descripcion'])
	return {
		'code': raw['codigoBDNS'],
		'slug': '%s-%s' % (raw['codigoBDNS'], slugify(title)[:70].strip('-')),
		'title': title,
		'organ': name_case(raw['organo']['nivel3'] or raw['organo']['nivel2']),
		'administration': name_case(raw['organo']['nivel2']),
		'published': raw['fechaRecepcion'],
		'open': bool(raw['abierto']),
		'start': raw['fechaInicioSolicitud'],
		'start_text': tidy(raw['textInicio'] or ''),
		'deadline': raw['fechaFinSolicitud'],
		'deadline_text': tidy(raw['textFin'] or ''),
		'budget': raw['presupuestoTotal'] or 0,
		'purpose': tidy(raw['descripcionFinalidad'] or ''),
		'kind': tidy(raw['tipoConvocatoria'] or ''),
		'instruments': [tidy(item['descripcion']) for item in raw['instrumentos']],
		'beneficiaries': [tidy(item['descripcion']) for item in raw['tiposBeneficiarios']],
		'sectors': [tidy(item['descripcion']) for item in raw['sectores']],
		'regions': [name_case(sub(r'^ES\w* - ', '', item['descripcion'])) for item in raw['regiones'] if item['descripcion'] != 'ES - ESPAÑA'] or ['toda España'],
		'funds': [tidy(item['descripcion']) for item in raw['fondos']],
		'bases': link(raw['urlBasesReguladoras']),
		'office': link(raw['sedeElectronica']),
		'documents': [(tidy(item['descripcion'] or item['nombreFic']), '%sconvocatorias/documentos?idDocumento=%d' % (API, item['id'])) for item in raw['documentos']],
	}

def tidy(text):
	text = ' '.join(text.split())
	letters = [char for char in text if char.isalpha()]
	return text[0].upper() + text[1:].lower() if letters and sum(char.isupper() for char in letters) > .6 * len(letters) else text

def name_case(text):
	return ' '.join(word if word in SMALL_WORDS and index else word[0].upper() + word[1:] for index, word in enumerate(tidy(text).lower().split())) if text else text

def link(url):
	return url if not url or url.startswith('http') else 'https://' + url

def slugify(text):
	return sub(r'[^a-z0-9]+', '-', normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()).strip('-')

def group(grants, field):
	groups = {}
	for grant in grants:
		for name in grant[field]:
			groups.setdefault(name, []).append(grant)
	return dict(sorted(groups.items(), key=lambda item: -len(item[1])))

def for_businesses(grant):
	# Grants that tick every beneficiary type are almost always nominative or catch-all
	# (sports clubs, festivals, town councils), not calls a freelancer or SME can apply to.
	return not ALL_BENEFICIARIES <= set(grant['beneficiaries'])

def is_listed_on_home(grant):
	return grant['open'] or bool(grant['start']) and date.fromisoformat(grant['start'][:10]) > TODAY

def describe(grant):
	return ' '.join(filter(None, ['Convocatoria de %s.' % grant['organ'], 'Plazo hasta el %s.' % spanish_date(grant['deadline']) if grant['deadline'] else '', 'Presupuesto de %s.' % euros(grant['budget']) if grant['budget'] else '', 'Para %s.' % ', '.join(grant['regions'])]))[:300]

def home(grants, regions, sectors):
	current = [grant for grant in grants if is_listed_on_home(grant)]
	open_count = sum(grant['open'] for grant in current)
	return '''<header class="hero">
<h1>Ayudas abiertas para autónomos y pymes</h1>
<p class="lead">%d convocatorias con el plazo abierto y %d que abren pronto. Actualizado el %s desde la Base de Datos Nacional de Subvenciones. Las cerradas siguen en las páginas de cada región y sector.</p>
<input class="search" type="search" placeholder="Busca por sector, región u organismo" aria-label="Buscar ayudas">
</header>
%s
<nav class="groups">
<section><h2>Por región</h2>%s</section>
<section><h2>Por sector</h2>%s</section>
</nav>''' % (open_count, len(current) - open_count, spanish_date(str(TODAY)), rows(current, ''), links(regions, 'region/'), links(sectors, 'sector/'))

def links(groups, folder):
	return '<ul>%s</ul>' % ''.join('<li><a href="%s%s.html">%s</a> <span class="count">%d</span></li>' % (folder, slugify(name), escape(name), len(members)) for name, members in groups.items())

def listing(title, grants, root):
	return '<header class="hero"><p class="crumb"><a href="%s">GrantRadar</a></p><h1>%s</h1><p class="lead">%d convocatorias, %d con el plazo abierto.</p></header>%s' % (root, escape(title), len(grants), sum(grant['open'] for grant in grants), rows(grants, root))

def rows(grants, root):
	return '<ol class="grants">%s</ol>' % ''.join('<li data-text="%s"><a href="%sayuda/%s.html"><span class="title">%s</span><span class="meta"><span class="organ">%s</span><span class="regions">%s</span>%s</span>%s</a></li>' % (escape(' '.join([grant['title'], grant['organ'], *grant['regions'], *grant['sectors']]).lower()), root, grant['slug'], escape(grant['title']), escape(grant['organ']), escape(', '.join(grant['regions'])), '<span class="budget">%s</span>' % euros(grant['budget']) if grant['budget'] else '', status(grant)) for grant in grants)

def status(grant):
	if not grant['open'] and grant['start'] and date.fromisoformat(grant['start'][:10]) > TODAY:
		return '<span class="status soon">Abre el %s</span>' % spanish_date(grant['start'])
	if not grant['open']:
		return '<span class="status closed">Cerrada</span>'
	if not grant['deadline']:
		return '<span class="status open">Abierta</span>'
	days = (date.fromisoformat(grant['deadline']) - TODAY).days
	return '<span class="status %s">%s</span>' % ('soon' if days <= 7 else 'open', 'Cierra hoy' if days == 0 else 'Quedan %d días' % days if days > 0 else 'Plazo vencido')

def grant_body(grant):
	facts = [
		('Estado', status(grant)),
		('Plazo', escape(spanish_date(grant['deadline']) if grant['deadline'] else grant['deadline_text'] or 'Sin fecha publicada')),
		('Inicio', escape(spanish_date(grant['start']) if grant['start'] else grant['start_text'])),
		('Presupuesto', euros(grant['budget']) if grant['budget'] else ''),
		('Organismo', escape(grant['organ'] if grant['organ'] == grant['administration'] else '%s, %s' % (grant['organ'], grant['administration']))),
		('Ámbito', ', '.join('<a href="../region/%s.html">%s</a>' % (slugify(name), escape(name)) for name in grant['regions'])),
		('Sectores', ', '.join('<a href="../sector/%s.html">%s</a>' % (slugify(name), escape(name)) for name in grant['sectors'])),
		('Quién puede pedirla', escape(', '.join(grant['beneficiaries']))),
		('Finalidad', escape(grant['purpose'])),
		('Tipo', escape(', '.join(filter(None, [grant['kind'], *grant['instruments']])))),
		('Fondos', escape(', '.join(grant['funds']))),
		('Publicada', spanish_date(grant['published'])),
	]
	sources = [('Ficha oficial en la BDNS', BDNS + grant['code'])] + [(name, url) for name, url in (('Bases reguladoras', grant['bases']), ('Sede electrónica', grant['office'])) if url] + grant['documents']
	return '''<article class="grant">
<p class="crumb"><a href="../">GrantRadar</a></p>
<h1>%s</h1>
%s<dl>%s</dl>
<h2>Documentos y enlaces oficiales</h2>
<ul class="sources">%s</ul>
<p class="note">Código BDNS %s. Datos de la Base de Datos Nacional de Subvenciones; comprueba siempre los requisitos y el plazo en la convocatoria oficial antes de solicitarla.</p>
</article>''' % (escape(grant['title']), closed_notice(grant), ''.join('<dt>%s</dt><dd>%s</dd>' % (name, value) for name, value in facts if value), ''.join('<li><a href="%s" rel="nofollow">%s</a></li>' % (escape(url), escape(name)) for name, url in sources), grant['code'])

def closed_notice(grant):
	if is_listed_on_home(grant):
		return ''
	region = grant['regions'][0]
	return '<p class="notice">Esta convocatoria está cerrada. Muchas se repiten cada año: mira las <a href="../region/%s.html">ayudas abiertas en %s</a> o <a href="../">todas las abiertas</a>.</p>\n' % (slugify(region), escape(region))

def spanish_date(value):
	months = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
	day = date.fromisoformat(value[:10])
	return '%d de %s de %d' % (day.day, months[day.month - 1], day.year)

def euros(amount):
	return '%s €' % '{:,.0f}'.format(amount).replace(',', '.')

def page(title, description, root, body, index=True):
	return '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s | GrantRadar</title>
<meta name="description" content="%s">
%s<link rel="stylesheet" href="%sstyle.css">
</head>
<body>
<main>
%s
</main>
<footer><a href="%s">GrantRadar</a> recoge cada día las ayudas para autónomos y pymes de la <a href="https://www.infosubvenciones.es/bdnstrans/GE/es/index">Base de Datos Nacional de Subvenciones</a>. Actualizado el %s.</footer>
<script src="%sfilter.js"></script>
</body>
</html>
''' % (escape(title), escape(description), '' if index else '<meta name="robots" content="noindex, follow">\n', root, body, root, spanish_date(str(TODAY)), root)

def write(path, content):
	open('docs/' + path, 'w').write(content)

main()
