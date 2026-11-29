"""Top Hacker News front-page stories, through kweo — this agent's own key can only open its sites."""
import json
import urllib.parse

import kweo

k = kweo.connect()
inputs = kweo.agent_inputs()
count = max(1, min(int(inputs.get("count", 10)), 30))
min_points = int(inputs.get("min_points", 0))

# Algolia's public HN API, opened as a page in kweo (the contained Python's network reaches only kweo).
query = urllib.parse.urlencode({
    "tags": "front_page",
    "hitsPerPage": 50,
    "attributesToRetrieve": "title,url,points,num_comments,author,created_at",
})
tab = k.open("https://hn.algolia.com/api/v1/search?" + query)
try:
    tab.wait(text="hits")
    data = json.loads(tab.text(max_chars=400000))
finally:
    tab.close()

stories = []
for h in data.get("hits", []):
    points = int(h.get("points") or 0)
    if points < min_points:
        continue
    item = "https://news.ycombinator.com/item?id=" + str(h.get("objectID"))
    stories.append({
        "title": h.get("title") or "",
        "url": h.get("url") or item,
        "points": points,
        "comments": int(h.get("num_comments") or 0),
        "by": h.get("author") or "",
        "hn_url": item,
    })
stories.sort(key=lambda s: s["points"], reverse=True)
stories = stories[:count]
for i, s in enumerate(stories, 1):
    print(f"{i:>2}. {s['title']}  ({s['points']} points, {s['comments']} comments)")
kweo.agent_output({"stories": stories})
