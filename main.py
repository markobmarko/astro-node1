import random
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from tekstovi import BAZA_TEKSTOVA

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

ZNAKOVI = ["Ovan", "Bik", "Blizanci", "Rak", "Lav", "Devica", "Vaga", "Skorpija", "Strelac", "Jarac", "Vodolija", "Ribe"]
ZNAK_SLIKE = {k: f"{k.lower()}.png" for k in ZNAKOVI}
ZNAK_SLIKE["Skorpija"] = "skorpija.png"

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "znakovi": ZNAKOVI, "slike": ZNAK_SLIKE})

@app.post("/subscribe")
async def subscribe(email: str = Form(...), znak: str = Form(...)):
    # Ovde će se samo ispisati podaci u logove Rendera, bez slanja mejlova
    print(f"NOVA PRIJAVA: {email} za znak {znak}")
    return RedirectResponse(url="/?subscribed=true", status_code=303)

@app.get("/horoskop/{znak}")
async def get_horoskop(request: Request, znak: str):
    lista = BAZA_TEKSTOVA.get(znak, ["Analiza nedostupna"])
    tekst = random.choice(lista)
    return templates.TemplateResponse("horoskop.html", {"request": request, "znak": znak, "tekst": tekst})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)