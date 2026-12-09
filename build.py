#!/usr/bin/env python3
"""Build static HTML using only Python's standard library."""
from pathlib import Path
from html import escape
from string import Template
from urllib.parse import urlparse, quote
import json, re, shutil
from datetime import date
ROOT = Path(__file__).resolve().parent
cfg = json.loads((ROOT/'site-config.json').read_text())
name = cfg['developer_name'].strip()
email = cfg['support_email'].strip()
store = cfg['app_store_url'].strip()
provider = cfg['hosting_provider'].strip()
effective = cfg['legal_effective_date'].strip()
if email and not re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+', email): raise SystemExit('Enter a valid support email.')
if store:
    u = urlparse(store)
    if u.scheme != 'https' or u.hostname != 'apps.apple.com' or not re.search(r'/id\d+(?:/|$)', u.path): raise SystemExit('Enter the real https://apps.apple.com/…/id… listing URL.')
if effective: date.fromisoformat(effective)
reviewed = cfg['legal_reviewed'] is True
ready = cfg['release_ready'] is True
if reviewed and not all([name,email,provider,effective]): raise SystemExit('Complete developer, email, hosting provider, effective date before marking legal reviewed.')
if ready and not (reviewed and store): raise SystemExit('Release requires reviewed legal pages and an App Store URL.')
contact = f'<a class="email-link" href="mailto:{escape(email,quote=True)}?subject=Longtermist%20Support">{escape(email)}</a>' if email else '<span class="missing">Support email will be added before launch.</span>'
button = f'<a class="button primary" href="{escape(store,quote=True)}">View on the App Store <span aria-hidden="true">↗</span></a>' if ready else '<span class="button primary prelaunch">Coming to iOS</span>'
legal_status = '' if reviewed else '<div class="draft-notice"><strong>Pre-release draft.</strong> Developer contact, production data practices and legal terms must be verified before publication.</div>'
common = dict(developer=escape(name or 'Longtermist developer (identity pending)'), contact=contact, hosting=escape(provider or 'Hosting provider to be confirmed'), effective=escape(effective or 'To be confirmed before release'), store_button=button, legal_status=legal_status, robots='' if ready else '<meta name="robots" content="noindex, nofollow">', year=str(date.today().year))
out=ROOT/'docs'; out.mkdir(exist_ok=True)
shutil.copytree(ROOT/'static',out,dirs_exist_ok=True)
(out/'.nojekyll').touch()
pages = {'index':('Longtermist — Small steps. Long horizons.','Build consistency with a personal habit and goal tracker.'),'support':('Support — Longtermist','Help with tracking goals, reminders, backups and purchases.'),'privacy':('Privacy Policy — Longtermist','How Longtermist handles personal information.'),'terms':('Terms of Use — Longtermist','Terms for using Longtermist.')}
base=Template((ROOT/'templates/layout.html').read_text())
for page,(title,desc) in pages.items():
    rel='./' if page=='index' else '../'
    dest=out if page=='index' else out/page
    dest.mkdir(exist_ok=True)
    paths={f'{p}_url':rel+('index.html' if p=='index' else p+'/index.html') for p in pages}
    nav=''.join(f'<a href="{paths[p+"_url"]}"'+(' aria-current="page"' if p==page else '')+f'>{label}</a>' for p,label in [('index','Home'),('support','Support'),('privacy','Privacy'),('terms','Terms')])
    vals=dict(common,**paths,root=rel,nav=nav,title=escape(title),description=escape(desc),body_class='home' if page=='index' else 'inner')
    body=Template((ROOT/'templates'/f'{page}.html').read_text()).substitute(vals)
    (dest/'index.html').write_text(base.substitute(vals,body=body),encoding='utf-8')
print(f'Built {len(pages)} pages in {out}. '+('Release configuration enabled.' if ready else 'Pre-release preview; do not submit to App Review yet.'))
