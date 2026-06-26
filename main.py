from fastapi import FastAPI,Query,HTTPException
import random
import uvicorn
app=FastAPI(
    title="Веб-сервер",
)

PREDICTIONS=[
    "Завтра на тебе чекає дуже приємна несподіванка",
    "Не бійся змін,бо вони завжди ведуть до кращого",
    "Твоя наполеглівість принесе тількі плідні результати",
    "Посміхнися та світ посміхнеться у відповідь",
    "Не відкладай на завтра те,що можна зробити сьогодні",
    "Ти отримаєш важливе повідомлення найближчим часом"
]

POEMS=[
    {
        "author":"Ліна Костенко",
        "theme":"життя",
        "text":"Життя іде і все без ніяких коректур"
    },
    {
        "author":"Ліна Костенко",
        "theme":"любов",
        "text":"Любові все підвладне,навіть і час"
    },
    {
        "author":"Василь Симоненко",
        "theme":"життя",
        "text":"Ти знаєш,що ти-справжня людина? Ти знаєш про це чи ні?"
    },
    {
        "author":"Василь Симоненко",
        "theme":"творчість",
        "text":"Слово то зброя,слово то клинок"
    },
    {
        "author":"Тарас Шевченко",
        "theme":"любов",
        "text":"Садок вишневий коло хати"
    },
    {
        "author":"Тарас Шевченко",
        "theme":"життя",
        "text":"Мені однаково,чи буду я жить в Україні,чи ні"
    },
    {
        "author":"Іван Франко",
        "theme":"творчість",
        "text":"Не бійтесь заглядати в глибінь душі"
    },
    {
        "author":"Іван Франко",
        "theme":"любов",
        "text":"Ой ти,дівчино,з горіха зерня"
    }
]

@app.get("/prediction",summary="випадкове передбачення"
)
async def get_prediction():
    return{"prediction":random.choice(PREDICTIONS)}

@app.get("/random-number",summary="випадкове число"
)
async def random_number():
    return{"number":random.randint(0,100)}

@app.get("/random-number/range",summary="випадкове число в діапазоні"
)
async def random_number_range(
    min_val:int=Query( 0,description="мінімум" ),
    max_val:int=Query( 100,description="максимум" )
):
    if min_val>max_val:
        raise HTTPException(
        status_code=400,
        detail="min не може бути більшим за max"
        )
    return{"number":random.randint(min_val,max_val)}

@app.get("/random-number/list",summary="набір випадкових чисел"
)
async def random_number_list(
    count:int=Query( 5,description="кількість" ),
    min_val:int=Query( 0,description="мінімум" ),
    max_val:int=Query( 100,description="максимум" )
):
    if min_val>max_val:
        raise HTTPException(
        status_code=400,
        detail="min не може бути більшим за max"
        )
    numbers=[random.randint(min_val, max_val) for _ in range(count)]
    return{"numbers":numbers,"count":count}

@app.get("/poem/random",summary="випадковий вірш"
)
async def random_poem():
    return random.choice(POEMS)

@app.get("/poem/author",summary="випадковий вірш конкретного автора"
)
async def poem_by_author(author:str=Query(...,description="прізвище автора")
):
    filtered=[p for p in POEMS if p["author"].lower()==author.lower()]
    if not filtered:
        raise HTTPException(
        status_code=404,
        detail=f"Автора '{author}' взагалі не знайдено"
        )
    return random.choice(filtered)

@app.get("/poem/theme",summary="випадковий вірш за конкретною темою"
)
async def poem_by_theme(theme:str=Query(...,description="Тема:любов,творчість,життя")
):
    filtered=[p for p in POEMS if p["theme"].lower()==theme.lower()]
    if not filtered:
        raise HTTPException(
        status_code=404,
        detail=f"Тему '{theme}' зовсім не знайдено"
        )
    return random.choice(filtered)

if __name__=="__main__":uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)