from fastapi import FastAPI,Request,Depends,Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from db import Base,engine,get_db
from models import Manga

Base.metadata.create_all(bind=engine)
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static/",StaticFiles(directory="static"),name="static")

@app.get("/")
def home(request:Request,db:Session=Depends(get_db)):
    mangas = db.query(Manga).all()
    return templates.TemplateResponse(
        "index.html",{"request":request,"mangas":mangas}
    )

@app.get("/manga/{manga_id}")
def item(request:Request,manga_id:int,db:Session=Depends(get_db)):
    manga = db.query(Manga).filter(Manga.id==manga_id).first()
    return templates.TemplateResponse(
        "manga.html",{"request":request,"manga":manga}
    )

@app.post("/manga")
def create(name:str=Form(...),genre:str=Form(...),image:str=Form(...),db:Session=Depends(get_db)):
    new_m = Manga(name=name,genre=genre,image=image)
    db.add(new_m)
    db.commit()
    db.refresh(new_m)
    return RedirectResponse("/",status_code=303)

