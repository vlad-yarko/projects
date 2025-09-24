from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from db import get_db, Note

app = FastAPI()

@app.get("/")
async def index(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Note))
        result = result.scalars().all()
        if result is None:
            raise HTTPException(status_code=500, detail="Database is not configured correctly")
        return {"message": "Welcome to FastAPI!"}
    except Exception:
        raise HTTPException(status_code=500, detail="Error connecting to the database")
