import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Anime Info API")

QUERY = """
query ($search: String) {
  Page(perPage: 10) {
    media(search: $search, type: ANIME) {
      id
      title { romaji english }
      episodes
      averageScore
      coverImage { large }
    }
  }
}
"""
@app.get("/video")
def video():
    return {"url": "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"}
@app.get("/")
def home():
    return {"status": "ok", "try": "/search?q=naruto"}

@app.get("/search")
async def search(q: str):
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.post(
            "https://graphql.anilist.co",
            json={"query": QUERY, "variables": {"search": q}},
        )
    if r.status_code != 200:
        raise HTTPException(502, "AniList request failed")
    return r.json()["data"]["Page"]["media"]
