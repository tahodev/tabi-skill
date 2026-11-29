#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
import json, re, subprocess, sys
root=Path(__file__).resolve().parents[1]
MAX_WORKERS=8; TIMEOUT=20
WARN_HOSTS={'www.kr.emb-japan.go.jp', 'culture.seoul.go.kr', 'kr.emb-japan.go.jp', 'emb-japan.go.jp', 'www.koreaexim.go.kr', 'www.kma.go.kr', 'data.seoul.go.kr', 'www.airport.kr', 'japanese.visitkorea.or.kr', 'www.mohw.go.kr', 'odp.airport.kr', 'ecos.bok.or.kr', 'koreaexim.go.kr', 'www.arex.or.kr', 'swopenapi.seoul.go.kr', 'apis.data.go.kr', 'openapi.tago.go.kr', 'arex.or.kr', 'openapi.seoul.go.kr', 'data.go.kr', 'www.safetydata.go.kr', 'safetydata.go.kr', 'api.data.go.kr'}
OPENAPI_HOSTS={'odp.airport.kr', 'ecos.bok.or.kr', 'koreaexim.go.kr', 'swopenapi.seoul.go.kr', 'apis.data.go.kr', 'openapi.tago.go.kr', 'openapi.seoul.go.kr', 'data.go.kr', 'www.safetydata.go.kr', 'safetydata.go.kr', 'api.data.go.kr'}
url_re=re.compile(r'https?://[^\s)"`\'。，、；：（）<>]+')
placeholders={'KEY':'INVALID_CI_KEY','SEOUL_KEY':'sample','KEXIM_KEY':'INVALID_CI_KEY','ECOS_KEY':'sample','CONTENT_ID':'126508','STATION_ID':'SUB0002','STN_ID':'108','TM_SEQ':'1','DEP_ID':'NAEK010','ARR_ID':'NAEK300','LON':'126.9780','LAT':'37.5665','START':'20260901','END':'20260930','AREA_NM':'%EB%AA%85%EB%8F%99','BASE_DATE':'20260919','TRAVEL_DATE':'20260919','RATE_DATE':'20260919','MONTH':'2026-09','TM_FC':'202609190600','CWA_API_KEY':'INVALID_CI_KEY'}
items={}
for path in root.glob('*/SKILL.md'):
    for raw in url_re.findall(path.read_text(encoding='utf-8')):
        url=raw.rstrip('.,;。,)')
        if re.search(r'/B551011/(?:Jpn|Kor|Eng)Service2$', url): continue  # service root is not an operation
        items.setdefault(url,set()).add(str(path.relative_to(root)))

def materialize(url):
    def sub(m): return placeholders.get(m.group(1),'ci-probe')
    # Match shell-style variables before bare braces, or ${TRAVEL_DATE}
    # becomes $20260919 and sends an invalid date to the API.
    url=re.sub(r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}',sub,url)
    url=re.sub(r'\{([A-Za-z_][A-Za-z0-9_]*)\}',sub,url)
    return re.sub(r'\$([A-Za-z_][A-Za-z0-9_]*)',sub,url)

def host(url): return re.match(r'https?://([^/:]+)',url).group(1).lower()
def warning_host(h): return any(h==x or h.endswith('.'+x) for x in WARN_HOSTS)
def openapi_host(h): return any(h==x or h.endswith('.'+x) for x in OPENAPI_HOSTS)
class VisibleTextParser(HTMLParser):
    """Exclude asset URLs and script/style data from HTML error detection."""
    def __init__(self):
        super().__init__()
        self.hidden = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in ('script', 'style') and self.hidden:
            self.hidden -= 1

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

def api_error(body):
    if re.match(r'\s*(?:<!doctype\s+html|<html\b)', body, re.I):
        parser = VisibleTextParser()
        parser.feed(body)
        body = ' '.join(parser.parts)
    pats=[r'ERROR-[0-9]+',r'"(?:resultCode|returnCode)"\s*:\s*"?(?!00\b|INFO-000\b|0\b)([A-Z0-9_-]+)',r'<resultCode>\s*(?!00<)([^<]+)']
    for p in pats:
        m=re.search(p,body,re.I)
        if m: return m.group(0)[:120]
    return None

def check(pair):
    original,owners=pair; url=materialize(original)
    owner=', '.join(sorted(owners))
    if not url: return ('SKIP',f'{owner}: {original} (runtime shell variable)')
    h=host(url)
    try:
        p=subprocess.run(['curl','-sS','-L','--connect-timeout','8','--max-time',str(TIMEOUT),'-A','skill-repo-health-check/1.0','-w','\n%{http_code}',url],capture_output=True,timeout=TIMEOUT+5)
        p.stdout=p.stdout.decode('utf-8','replace')
        body,_,code=p.stdout.rpartition('\n'); code=code.strip() or '000'
    except subprocess.TimeoutExpired: body=''; code='000'
    templated=original!=url
    if warning_host(h) and (code=='000' or (h.endswith('emb-japan.go.jp') and code=='403')): return ('WARN',f'{owner}: {code} {original} (known geo/network restriction)')
    if code=='000': return ('FAIL',f'{owner}: 000 {original}')
    if code.startswith(('2','3')):
        err=api_error(body[:200000])
        if err:
            if templated and openapi_host(h): return ('OK',f'{owner}: {code} {original} (template probe returned expected API status: {err})')
            return ('FAIL',f'{owner}: {code} {original} (API-level error: {err})')
        return ('OK',f'{owner}: {code} {original}')
    if code in ('400','401','403') and openapi_host(h):
        if re.search(r'NO_OPENAPI_SERVICE_ERROR|해당 오픈API 서비스가 없거나 폐기됨', body, re.I): return ('FAIL',f'{owner}: {code} {original} (operation missing or retired)')
        return ('OK',f'{owner}: {code} {original} (endpoint exists; auth/parameters required)')
    return ('FAIL',f'{owner}: {code} {original}')

def main():
    failed=False
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures=[pool.submit(check,x) for x in items.items()]
        for f in as_completed(futures):
            status,msg=f.result(); print(f'{status:5} {msg}')
            failed |= status=='FAIL'
    print(f'Checked {len(items)} unique URLs with {MAX_WORKERS} workers and {TIMEOUT}s/request cap')
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
