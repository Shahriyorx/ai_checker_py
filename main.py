from fastapi import FastAPI

app = FastAPI()

news_data = {1: {"Oxunjon": "News 1", "Cs da bot": "Content of news 1"},
        2: {"title": "News 2", "content": "Content of news 2"},
        3: {"title": "News 3", "content": "Content of news 3"}}

@app.get("/news/{pk}")
def get_news(pk: int):
    return news_data.get(pk, {"error": "News not found"})

@app.get("/news/")
def news():
    return {result}