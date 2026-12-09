"""Checks the Market page data block (today-data) in index.html.

The block is JSON inside <script type="application/json">. If any text in it contained
"</script>" or "<!--", the browser would end the block early and treat the rest as page
HTML, so a news headline could inject markup. JSON lets "<" be written as \\u003c, which
the page reads back as the same character, so every "<" inside the block is escaped.

  python3 .github/scripts/today_data.py          check only, exit 1 if anything is wrong
  python3 .github/scripts/today_data.py --fix    escape "<" in place, then check
"""
import json
import sys

PATH = "index.html"
OPEN = '<script type="application/json" id="today-data">'


def main() -> int:
    fix = "--fix" in sys.argv
    html = open(PATH, encoding="utf-8").read()
    if html.count(OPEN) != 1:
        print(f"today-data: expected 1 block, found {html.count(OPEN)}")
        return 1
    a = html.index(OPEN) + len(OPEN)
    # Read the JSON value itself (a "</script>" inside a string doesn't stop the decoder),
    # so the real end of the block is known even when the text would break the HTML.
    lead = len(html[a:]) - len(html[a:].lstrip())
    try:
        data, used = json.JSONDecoder().raw_decode(html, a + lead)
    except ValueError as e:
        print(f"today-data: not valid JSON: {e}")
        return 1
    b = used
    tail = html[b:]
    if not tail.lstrip().startswith("</script>"):
        print("today-data: block does not end with </script> right after the JSON")
        return 1
    body = html[a:b]
    if "<" in body:
        if not fix:
            print(f"today-data: contains {body.count('<')} '<'; write it as \\u003c (run with --fix)")
            return 1
        html = html[:a] + body.replace("<", "\\u003c") + html[b:]
        open(PATH, "w", encoding="utf-8").write(html)
        print(f"today-data: escaped {body.count('<')} '<' character(s)")
    links = [x.get("u") for x in data.get("news", []) + data.get("calendar", [])]
    links += [s[1] for t in data.get("top", []) for s in t.get("srcs", []) if len(s) > 1]
    bad = [u for u in links if u and not str(u).startswith("https://")]
    if bad:
        print("today-data: links must start with https:// :", bad[:5])
        return 1
    print("today-data: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
