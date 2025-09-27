from __future__ import annotations

import random
from pathlib import Path
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Quote Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Quote(BaseModel):
    text: str
    author: str = "Unknown"


_QUOTES: List[Quote] = [
    Quote(text="他们分两百万，朕分一百万，还要朕感谢他们吗？！", author="查到假账的大明会计 嘉靖帝"),
    Quote(text="Know is know, noknow is noknow.", author="孔夫子"),
    Quote(text="大丈夫生居天地间，岂能郁郁久居人下！.", author="东汉跳槽王 吕奉先"),
    Quote(text="湖水太凉，头皮太痒。", author="东林党发型顾问 钱谦益"),
    Quote(text="陛下何故谋反", author="小高王"),
    Quote(text="大明两京一十三省在我肩上扛着", author="大明举重冠军高老师"),
    Quote(text="安得广厦千万间，大庇天下寒士俱欢颜（然后收租）。", author="仇恨成都青少年的包工头 杜甫"),
    Quote(text="臣心中只有大汉，没有自己", author="新朝试用期皇帝 王莽"),
    Quote(text="朕广开言路，从不因言治罪！", author="大周文字鉴赏家 武则天"),
    Quote(text="朕略萌", author="至道大圣大明孝皇帝")
    
]


@app.get("/api/quotes", response_model=List[Quote])
def list_quotes() -> List[Quote]:
    return list(_QUOTES)


@app.get("/api/quotes/random", response_model=Quote)
def random_quote() -> Quote:
    if not _QUOTES:
        raise HTTPException(status_code=404, detail="No quotes available")
    return random.choice(_QUOTES)


@app.post("/api/quotes", response_model=Quote, status_code=201)
def create_quote(quote: Quote) -> Quote:
    _QUOTES.append(quote)
    return quote


static_dir = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(static_dir / "index.html")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
