"""检查实际构建产物中的本地链接与必需页面。"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value and ((tag == 'a' and key == 'href') or (tag in {'script', 'img', 'link'} and key in {'src', 'href'})):
                self.urls.append(value)


def main():
    root = Path(__file__).resolve().parents[1] / 'site'
    pages = list(root.rglob('*.html'))
    if not pages or not (root / 'index.html').is_file():
        raise SystemExit('未找到网站构建产物。')
    failures = []
    for page in pages:
        parser = Links()
        parser.feed(page.read_text(encoding='utf-8'))
        for url in parser.urls:
            parsed = urlsplit(url)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = unquote(parsed.path)
            if path.startswith('/llm-learning/'):
                target = root / path.removeprefix('/llm-learning/')
            elif path.startswith('/'):
                target = root / path.lstrip('/')
            else:
                target = page.parent / path
            if not target.exists():
                failures.append(f'{page.relative_to(root)} -> {url}')
    if failures:
        raise SystemExit('\n'.join(failures))
    print(f'PASS: {len(pages)} 个 HTML 页面的本地链接与资源路径均存在。')


if __name__ == '__main__':
    main()
