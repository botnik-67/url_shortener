from fastapi import FastAPI, HTTPException
import shemas
import crud
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db, engine, Base
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post('/urls')
def url_short(url: shemas.URLCreate, db: Session = Depends(get_db)):
    answ = crud.create_url(db=db, url=url)
    return answ

@app.get('/{short_code}')
def url_clic(short_code: str, db: Session = Depends(get_db)):
    ur = crud.get_url_by_code(db=db, code=short_code)
    if ur == None:
        raise HTTPException(status_code=404, detail="URL not found")
    else:
        crud.update_clicks(db=db, db_item=ur)
        return RedirectResponse(url=str(ur.original_url))