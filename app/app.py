from fastapi import FastAPI,HTTPException
from app.schemas import PostCreates,PostReturn
app=FastAPI()

text_post = {
    1: {"title": "New Post", "content": "Cool test post"},
    2: {"title": "Python Tip", "content": "Use list comprehensions for cleaner loops."},
    3: {"title": "Daily Motivation", "content": "Consistency beats intensity every time."},
    4: {"title": "Fun Fact", "content": "The first computer bug was an actual moth found in a Harvard Mark II."},
    5: {"title": "Update", "content": "Just launched my new project! Excited to share more soon."},
    6: {"title": "Tech Insight", "content": "Async IO in Python can massively speed up I/O-bound tasks."},
    7: {"title": "Quote", "content": "Programs must be written for people to read."},
    8: {"title": "Weekend Plans", "content": "Might finally clean up my GitHub repos... or just relax."},
    9: {"title": "Question", "content": "What’s the most underrated Python library you’ve ever used?"},
    10: {"title": "Mini Announcement", "content": "New video drops tomorrow covering cool Python features!"}
}

#query parameter
@app.get("/post")
def get_all_posts(limit:int=None):
    if limit is not None:
        return tuple(text_post.values())[:limit]
    return text_post

@app.get("/post/{id}")
def get_post(id:int=None):
    if id not in text_post:
        raise HTTPException(status_code=404,detail="Post Not found")
    return text_post.get(id)

@app.post("/posting")
def create_post(post:PostCreates)->PostReturn:
    newPost={"title":post.title,"content":post.content}
    text_post[max(text_post.keys())]=newPost
    return newPost