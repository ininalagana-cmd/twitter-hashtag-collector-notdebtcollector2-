import argparse, json, html
from datetime import date, timedelta
from urllib.parse import quote
from playwright.sync_api import sync_playwright

def parse(a):
    t = a.query_selector("time")
    if not t:
        return None
    href = t.evaluate("e => e.closest('a').getAttribute('href')")
    p = href.split("/")
    if len(p) < 4:
        return None
    txt = a.query_selector('[data-testid="tweetText"]')
    return {"id": p[3], "user": p[1], "url": "https://x.com" + href,
            "time": t.get_attribute("datetime"),
            "text": txt.inner_text() if txt else ""}

def scroll(page, seen, store, idle_max=4):
    idle = 0
    while idle < idle_max:
        new = 0
        for a in page.query_selector_all('article[data-testid="tweet"]'):
            d = parse(a)
            if d and d["id"] not in seen:
                seen.add(d["id"]); store.append(d); new += 1
        idle = 0 if new else idle + 1
        page.mouse.wheel(0, 2500)
        page.wait_for_timeout(1500)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--user", required=True, help="username X kamu (tanpa @)")
    ap.add_argument("--start", required=True)  # YYYY-MM-DD
    ap.add_argument("--end", required=True)
    ap.add_argument("--step", type=int, default=7)
    a = ap.parse_args()

    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context("profil_browser", headless=False)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://x.com/login")
        input("Login ke X di browser, lalu tekan Enter di sini...")

        # 1) kumpulkan likes
        liked, _s = [], set()
        page.goto(f"https://x.com/{a.user}/likes")
        page.wait_for_timeout(3000)
        scroll(page, _s, liked, idle_max=6)
        liked_ids = {d["id"] for d in liked}

        # 2) cari per jendela waktu
        posts, seen = [], set()
        cur = date.fromisoformat(a.start)
        end = date.fromisoformat(a.end)
        while cur < end:
            nxt = min(cur + timedelta(days=a.step), end)
            q = quote(f"#{a.tag} since:{cur} until:{nxt}")
            page.goto(f"https://x.com/search?q={q}&f=live")
            page.wait_for_timeout(3000)
            scroll(page, seen, posts)
            print(f"{cur} -> {nxt}: total {len(posts)}")
            cur = nxt
        ctx.close()

    posts.sort(key=lambda d: d["time"])
    for d in posts:
        d["liked"] = d["id"] in liked_ids
    json.dump(posts, open("hasil.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    def block(title, items):
        rows = "".join(
            f'<li><b>{html.escape(d["time"][:10])}</b> '
            f'<a href="{d["url"]}">@{d["user"]}</a><br>{html.escape(d["text"])}</li>'
            for d in items)
        return f"<h2>{title} ({len(items)})</h2><ol>{rows}</ol>"

    with open("hasil.html", "w", encoding="utf-8") as f:
        f.write("<meta charset='utf-8'><body style='font-family:sans-serif'>"
                + block("Sudah di-like", [d for d in posts if d["liked"]])
                + block("Belum di-like", [d for d in posts if not d["liked"]]))

if __name__ == "__main__":
    main()
