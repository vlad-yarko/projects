from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import uvicorn


class BlogPost(BaseModel):
    title: str = Field(..., min_length=5)
    content: Optional[str] = Field(None, max_length=500)
    tags: list[str] = Field(...)
    views: int = Field(..., ge=1)


app = FastAPI()


@app.post('/blog', response_model=BlogPost)
async def blog_hand(blog: BlogPost):
    return blog


if __name__ == '__main__':
    uvicorn.run('o.blog:app')
