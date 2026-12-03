import string, secrets
from sqlalchemy.orm import Session
import models
import shemas


def generate_short_code(length: int = 6) -> str:
    alphabet = string.ascii_letters + string.digits
    k = ''
    for i in range(length):
        j = secrets.choice(alphabet)
        k += j
    return k

def create_url(db: Session, url: shemas.URLCreate):
    code = generate_short_code()
    db_item = models.URLItem(original_url=str(url.original_url), short_code=code)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_url_by_code(db: Session, code: str):
    return db.query(models.URLItem).filter(models.URLItem.short_code == code).first()

def update_clicks(db: Session, db_item: models.URLItem):
    db_item.clicks += 1
    db.commit()
    db.refresh(db_item)
    return db_item