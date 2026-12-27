"""Check the anonymous visitor path for the Super Kanban project links only."""
from html.parser import HTMLParser
from pathlib import Path
import subprocess
from urllib.parse import urldefrag, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HOSTS = {'github.com', 'topmindspace.github.io'}


class ProjectLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_section = False
        self.links = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section':
            self.in_section = attrs.get('id') == 'dsh-plugins'
        if self.in_section and tag == 'a' and 'href' in attrs:
            link = urldefrag(attrs['href']).url
            url = urlsplit(link)
            if not url.netloc and not url.scheme:
                return
            if url.scheme != 'https' or url.netloc not in HOSTS:
                raise ValueError(f'Unexpected project destination: {link}')
            self.links.add(link)

    def handle_endtag(self, tag):
        if tag == 'section':
            self.in_section = False


def main():
    section = ProjectLinks()
    section.feed((ROOT/'index.html').read_text(encoding='utf-8'))
    if not section.links:
        raise SystemExit('No public Kanban links found')
    failed = []
    for url in sorted(section.links):
        # Disable user curl config, do not authenticate or follow arbitrary redirects.
        result = subprocess.run(['curl', '-q', '-sS', '--max-time', '15', '--retry', '1',
                                 '--proto', '=https', '-o', '/dev/null', '-w', '%{http_code}', url],
                                capture_output=True, text=True)
        code = result.stdout.strip()
        print(code, url, flush=True)
        if result.returncode or not code.startswith('2'):
            failed.append(url)
    if failed:
        raise SystemExit(f'{len(failed)} links need anonymous verification')


if __name__ == '__main__':
    main()
