from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

import database, models, schemas, crud


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="URL Shortener", version="0.1.0")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten", response_model=schemas.URLResponse, status_code=201)
def shorten_url(url_data: schemas.URLCreate, db: Session = Depends(get_db)):
    # В Pydantic v2 HttpUrl можно привести к строке так:
    url = str(url_data.url)
    db_url = crud.create_short_url(db, url)
    short_url = f"http://localhost:8000/{db_url.short_key}"
    return {
        "url": url,
        "short_url": short_url,
        "short_key": db_url.short_key
    }

@app.get("/{short_key}")
def redirect_to_url(short_key: str, db: Session = Depends(get_db)):
    db_url = crud.get_url_by_key(db, short_key)
    if not db_url:
        raise HTTPException(status_code=404, detail="Ссылка не найдена")
    return RedirectResponse(db_url.original_url)