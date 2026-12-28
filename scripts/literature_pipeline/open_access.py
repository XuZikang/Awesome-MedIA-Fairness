"""Additional public full-text locations. Never persist provider credentials or PDF bytes."""
import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit

PDF_HOSTS = {
    'assets-eu.researchsquare.com', 'assets.researchsquare.com', 'www.researchsquare.com',
    'www.preprints.org', 'link.springer.com', 'www.nature.com', 'journals.plos.org',
    'bmjopen.bmj.com', 'www.frontiersin.org', 'www.mdpi.com', 'www.jmir.org',
    'arxiv.org', 'www.medrxiv.org', 'www.biorxiv.org', 'pmc.ncbi.nlm.nih.gov',
    'academic.oup.com', 'raw.githubusercontent.com', 'proceedings.mlr.press',
}


def allowed_pdf(url):
    try:
        u = urlsplit(url)
        if u.scheme != 'https' or u.netloc not in PDF_HOSTS or u.query or u.fragment:
            return False
        if u.netloc == 'raw.githubusercontent.com':
            return bool(re.fullmatch(r'/mlresearch/v\d+/main/assets/[\w.-]+/[\w.-]+\.pdf', u.path))
        return True
    except (ValueError, TypeError):
        return False


class PublicRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not allowed_pdf(newurl):
            raise ValueError('Unverified PDF redirect')
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def lookup(url, timeout):
    with urllib.request.urlopen(url, timeout=min(12, timeout)) as response:
        return json.loads(response.read(2_000_000))


def locations(paper, timeout, errors):
    doi = str(paper.get('doi', '')).strip().lower()
    if not re.fullmatch(r'10\.\d{4,9}/[a-z0-9._;()/:+-]+', doi):
        return
    rs = re.fullmatch(r'10\.21203/rs\.3\.(rs-\d+)/(v\d+)', doi)
    if rs:
        yield 'pdf', f'https://www.researchsquare.com/article/{rs[1]}/{rs[2]}.pdf'
    pp = re.fullmatch(r'10\.20944/preprints(\d+\.\d+)\.(v\d+)', doi)
    if pp:
        yield 'pdf', f'https://www.preprints.org/manuscript/{pp[1]}/{pp[2]}/download'
    email = os.getenv('UNPAYWALL_EMAIL') or os.getenv('NCBI_EMAIL')
    if not paper.get('pmcid'):
        try:
            url = 'https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?' + urlencode(
                {'ids': doi, 'format': 'json', 'tool': 'MedIAFairness'})
            for row in lookup(url, timeout).get('records', []):
                pmc = row.get('pmcid', '')
                if str(row.get('doi', '')).lower() == doi and re.fullmatch(r'PMC\d+', pmc):
                    yield 'xml', f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML'
        except (OSError, ValueError, TypeError, AttributeError):
            errors.append('pmc_lookup')
    providers = [('openalex', 'https://api.openalex.org/works/https://doi.org/' + quote(doi),
                  'locations')]
    if os.getenv('OPENALEX_API_KEY'):
        name, url, field = providers[0]
        providers[0] = name, url + '?' + urlencode({'api_key': os.environ['OPENALEX_API_KEY']}), field
    if email:
        providers.append(('unpaywall', 'https://api.unpaywall.org/v2/' + quote(doi) +
                          '?' + urlencode({'email': email}), 'oa_locations'))
    for name, url, field in providers:
        try:
            result = lookup(url, timeout)
            if str(result.get('doi', '')).lower().removeprefix('https://doi.org/') != doi:
                continue
            for item in result.get(field) or []:
                if name == 'openalex' and not item.get('is_oa'):
                    continue
                pdf = item.get('pdf_url') or item.get('url_for_pdf')
                if pdf and allowed_pdf(pdf):
                    yield 'pdf', pdf
        except (OSError, TypeError, ValueError, AttributeError):
            errors.append(name + '_lookup')


def local_pdf(paper):
    pid = paper.get('id', '')
    if not re.fullmatch(r'p-[a-f0-9]+', pid):
        return None
    path = Path(os.getenv('LITERATURE_PDF_DIR', '.local/pdfs')) / (pid + '.pdf')
    if path.is_file() and not path.is_symlink():
        return path
    return None


def pdf_text(body, title, timeout):
    if not body.startswith(b'%PDF-') or len(body) > 20_000_000:
        raise ValueError('Invalid PDF')
    text = subprocess.run(['pdftotext', '-layout', '-', '-'], input=body,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                          timeout=timeout, check=True).stdout.decode('utf-8')
    def key(value):
        return ''.join(c for c in value.casefold() if c.isalnum())
    if not key(title) or key(title) not in key(text[:8000]):
        raise ValueError('PDF title mismatch')
    return text
