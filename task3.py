from urllib.parse import urlparse


def url_parser(path: str) -> list:
    domains = set()

    try:
        with open(path, "r", encoding="utf-8") as f:
            for l in f:
                url = l.strip()
                if not url:
                    continue
                parsed = urlparse(url)
                if parsed.netloc:
                    domains.add(parsed.netloc.lower())

    except FileNotFoundError as e:
        print(f"файл с путем {path} не найден!")
        return []

    return sorted(domains)


result = url_parser("example3.txt")
print(f"колво уникальных домеонв: {len(result)}")
for d in result:
    print(d)
