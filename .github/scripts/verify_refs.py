import json, re, sys, time, urllib.parse, urllib.request

PMID_RE = re.compile(r'PMID[:\s#]*((?:\d[\s\-]*){5,9}\d)', re.I)
DOI_RE = re.compile(r'10\.\d{4,9}/[^\s,\)\]\"<>]+', re.I)


def _get(url, timeout=30):
    req = urllib.request.Request(url, headers={'User-Agent': 'OncoDocAcademy-vte-cards/1.0 (mailto:oncodocacademy@gmail.com)'})
    return urllib.request.urlopen(req, timeout=timeout).read().decode('utf-8', 'replace')


def verify_caption(caption):
    # DOI/PMID identifiers are verified when present. Guideline sources
    # without one (e.g. NICE, CBAHI PC.26, the SGH VTE form) are not a
    # failure on absence alone; an unresolvable DOI/PMID still fails.
    problems = []
    pmids = []
    for m in PMID_RE.finditer(caption):
        p = re.sub(r'[\s\-]', '', m.group(1))
        if p not in pmids:
            pmids.append(p)
    dois = []
    for m in DOI_RE.finditer(caption):
        d = m.group(0).rstrip(').,;:\u2014-').lower()
        if d not in dois:
            dois.append(d)
    for p in pmids:
        try:
            data = json.loads(_get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=' + p))
            res = data.get('result', {})
            if p not in res or 'error' in (res.get(p) or {}):
                problems.append('PMID ' + p + ' does not resolve in PubMed')
        except Exception as e:
            problems.append('PMID ' + p + ' lookup failed: ' + str(e)[:120])
        time.sleep(0.4)
    for d in dois:
        try:
            data = json.loads(_get('https://api.crossref.org/works/' + urllib.parse.quote(d, safe='')))
            if data.get('status') != 'ok':
                problems.append('DOI ' + d + ' does not resolve in Crossref')
        except Exception as e:
            problems.append('DOI ' + d + ' lookup failed: ' + str(e)[:120])
        time.sleep(0.3)
    return problems


if __name__ == '__main__':
    text = sys.stdin.read() if len(sys.argv) < 2 else sys.argv[1]
    bad = verify_caption(text)
    if bad:
        print('Reference check failed:')
        for b in bad:
            print(' -', b)
        sys.exit(1)
    print('References resolve.')
