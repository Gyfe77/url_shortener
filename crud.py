from sqlalchemy.orm import Session
import models

def get_url_by_key(db: Session, short_key: str):
    return db.query(models.URL).filter(models.URL.short_key == short_key).first()

def get_url_by_original(db: Session, original_url: str):
    return db.query(models.URL).filter(models.URL.original_url == original_url).first()

def create_short_url(db: Session, url: str):
    existing_url = get_url_by_original(db, url)
    if existing_url:
        return existing_url

    for _ in range(10):
        short_key = models.URL.generate_short_key()
        if not get_url_by_key(db, short_key):
            db_url = models.URL(
                original_url=url,
                short_key=short_key
            )
            db.add(db_url)
            db.commit()
            db.refresh(db_url)
            return db_url

    raise Exception("Не удалось сгенерировать уникальный ключ")