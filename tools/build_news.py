#!/usr/bin/env python3
"""Build the Florida News pages from the article files in news/src/.

    python3 tools/build_news.py

Each news/src/YYYY-MM-DD-slug.md starts with "key: value" lines (title, date,
summary, topic, place, video), then a line of ---, then the article. Add start
(seconds) only when the video is a full episode rather than a clip. Add image (a file
in assets/img/news/, normally the clip thumbnail) for social previews, and credit when
that image needs a photo credit. Add recorded (YYYY-MM-DD) when the episode aired on a
different day than the article's date, which is the day it goes live.
The body supports paragraphs, "## " headings, "> " pull quotes and [links](url).
Writes news/<slug>.html for every article, and florida-news.html as the index.
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://thepatrickcarrshow.com"
REQUIRED = ("title", "date", "summary", "topic", "place", "video")


def load(path):
    head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    article = dict(line.split(": ", 1) for line in head.splitlines())
    missing = [key for key in REQUIRED if key not in article]
    if missing:
        raise SystemExit(f"{path.name}: missing {', '.join(missing)}")
    article["body"] = body.strip()
    article["slug"] = path.stem[11:]
    day = datetime.date.fromisoformat(article["date"])
    article["nice_date"] = f"{day:%B} {day.day}, {day.year}"
    aired = datetime.date.fromisoformat(article.get("recorded", article["date"]))
    article["nice_aired"] = f"{aired:%B} {aired.day}, {aired.year}"
    return article


def inline(text):
    text = html.escape(text, quote=False)
    return re.sub(
        r"\[([^\]]+)\]\((https://[^)\s]+)\)",
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        text,
    )


def render_body(text):
    out = []
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(block.split())
        if block.startswith("## "):
            out.append(f"<h2>{inline(block[3:])}</h2>")
        elif block.startswith("> "):
            out.append(f"<blockquote><p>{inline(block[2:])}</p></blockquote>")
        else:
            out.append(f"<p>{inline(block)}</p>")
    return "\n        ".join(out)


def page(root, title, description, url, main, extra_head="", og_type="website",
         image="logo-neon-black.png"):
    """Wrap a page in the site's own header and footer, taken from contact.html."""
    shell = (ROOT / "contact.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site-header">.*?</header>', shell, re.S).group(0)
    footer = re.search(r'<footer class="site-footer">.*?</footer>', shell, re.S).group(0)
    header = header.replace(' class="active"', "")
    header = header.replace('href="florida-news.html"', 'href="florida-news.html" class="active"')
    if root:
        local = r'(href|src)="(?!https?:|#|mailto:)'
        header = re.sub(local, rf'\1="{root}', header)
        footer = re.sub(local, rf'\1="{root}', footer)
    title, description = html.escape(title), html.escape(description)
    return f"""<!DOCTYPE html>
<!-- Built by tools/build_news.py. Edit the article in news/src/, not this file. -->
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <script src="{root}js/pixel.js?v=6"></script>
  <title>{title} | The Patrick Carr Show</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{SITE}/assets/img/{image}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="{og_type}">
  <link rel="icon" href="{root}assets/img/logo-neon.png" type="image/png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}css/styles.css?v=12">
  <link rel="stylesheet" href="{root}css/news.css?v=1">{extra_head}
</head>
<body>

  {header}

{main}

  {footer}

  <script src="{root}js/config.js?v=15"></script>
  <script src="{root}js/main.js?v=15"></script>
</body>
</html>
"""


def article_page(a):
    url = f"{SITE}/news/{a['slug']}.html"
    start = int(a.get("start", 0))
    video_url = f"https://www.youtube-nocookie.com/embed/{a['video']}"
    video_note = f"From The Patrick Carr Show, {a['nice_aired']}."
    if start:
        video_url += f"?start={start}"
        video_note = f"Watch the segment from {a['nice_aired']}. It starts at {start // 60}:{start % 60:02d}."
    image = f"news/{a['image']}" if "image" in a else "logo-neon-black.png"
    credit = f"\n      <p class=\"news-foot\">{inline(a['credit'])}</p>" if "credit" in a else ""
    data = json.dumps({
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": a["title"],
        "description": a["summary"],
        "image": f"{SITE}/assets/img/{image}",
        "datePublished": a["date"],
        "mainEntityOfPage": url,
        "author": {"@type": "Organization", "name": "The Patrick Carr Show", "url": SITE},
        "publisher": {"@type": "Organization", "name": "The Patrick Carr Show", "url": SITE},
    }, ensure_ascii=False).replace("</", "<\\/")
    main = f"""  <main class="container news-article">
    <article>
      <p class="news-meta"><a href="../florida-news.html">Florida News</a> <span>{html.escape(a['place'])}</span> <time datetime="{a['date']}">{a['nice_date']}</time></p>
      <h1>{html.escape(a['title'])}</h1>
      <p class="news-summary">{html.escape(a['summary'])}</p>
      <div class="news-video">
        <iframe src="{video_url}" title="Watch this story on The Patrick Carr Show" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe>
      </div>
      <p class="news-video-note">{video_note}</p>
      <div class="news-body">
        {render_body(a['body'])}
      </div>
      <p class="news-foot">Adapted from The Patrick Carr Show. Have a tip or a correction? <a href="../story.html">Send it to us</a>.</p>{credit}
    </article>
  </main>"""
    ld = f'\n  <script type="application/ld+json">{data}</script>'
    return page("../", a["title"], a["summary"], url, main, ld, "article", image)


def index_page(articles):
    items = "\n".join(f"""      <li>
        <a href="news/{a['slug']}.html">
          <p class="news-meta"><span>{html.escape(a['place'])}</span> <time datetime="{a['date']}">{a['nice_date']}</time></p>
          <h2>{html.escape(a['title'])}</h2>
          <p>{html.escape(a['summary'])}</p>
        </a>
      </li>""" for a in articles)
    main = f"""  <section class="page-hero">
    <div class="container">
      <h1>Florida <span class="accent">News</span></h1>
      <p>Stories from the show, with sources you can check.</p>
    </div>
  </section>

  <main class="container">
    <ul class="news-list">
{items}
    </ul>
  </main>"""
    return page("", "Florida News",
                "Florida news and opinion from The Patrick Carr Show, with sources.",
                f"{SITE}/florida-news.html", main)


def main():
    sources = sorted((ROOT / "news/src").glob("*.md"), reverse=True)
    articles = [load(path) for path in sources]
    for a in articles:
        (ROOT / "news" / f"{a['slug']}.html").write_text(article_page(a), encoding="utf-8")
    (ROOT / "florida-news.html").write_text(index_page(articles), encoding="utf-8")
    print(f"Built {len(articles)} article(s)")


if __name__ == "__main__":
    main()
