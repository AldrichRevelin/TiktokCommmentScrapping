import requests
import json
import csv
import re

post_url = [
    "https://www.tiktok.com/@musuhwanita/video/7521365916442004737",
    "https://www.tiktok.com/@musuhwanita/video/7574062437863918849",
    "https://www.tiktok.com/@musuhwanita/video/7536226762552921361"
]

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.7',
    'pragma': 'no-cache',
    'referer': 'https://www.tiktok.com/@musuhwanita',
    'sec-ch-ua': '"Chromium";v="130", "Brave";v="130", "Not?A_Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def remove_emoji(text):
    # Menghapus karakter non-ASCII (emoji)
    cleaned = re.sub(r'[^\x00-\x7F]+', '', text)
    # Rapikan spasi ganda
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned

all_results = []

def fetch_comments(post_url):

    post_id = post_url.split('/')[-1]
    cursor = 0

    while True:
        url = f"https://www.tiktok.com/api/comment/list/?aid=1988&aweme_id={post_id}&count=20&cursor={cursor}"
        response = requests.get(url, headers=headers)
        data = json.loads(response.text)

        comments = data.get("comments", [])
        if not comments:
            break

        for cm in comments:
            text = cm.get("text", "")
            clean_text = remove_emoji(text)

            all_results.append({
                "post_url": post_url,
                "comment_id": cm.get("cid"),
                "user_id": cm.get("user", {}).get("uid"),
                "nickname": cm.get("user", {}).get("nickname"),
                "comment_text": clean_text
            })

        if data.get("has_more") == 1:
            cursor += 20
            print(f"[{post_id}] Next cursor → {cursor}")
        else:
            print(f"[{post_id}] Done!")
            break

for url in post_url:
    print(f"\nScraping: {url}")
    fetch_comments(url)

csv_filename = "tiktok_comments.csv"

with open(csv_filename, mode='w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=[
        "post_url", "comment_id", "user_id", "nickname", "comment_text"
    ])
    writer.writeheader()
    writer.writerows(all_results)

print(f"\n🎉 Data has been Saved: {csv_filename}")
