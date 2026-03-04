import math
from fastapi import FastAPI, Header
from typing import List, Annotated

app = FastAPI()

test = [1,23,4]

@app.get("/sum/{i}")
def sum(i: int, token: Annotated[str, Header()]):
    """
    Dokumentacja dla funkcji sum :)
    """
    if token != 'asd':
        return "DUPA"
    return int(math.fsum([1, i]))

@app.post("/sum")
def sum_post(list: List[int|float]):
    """
    Dokumentacja dla funkcji sum_post :)
    """
    return {
        "reponse": math.fsum(list)
    }

# dokumentuje funkcje

print(sum.__doc__)

@app.get("/")
def main():
    return """<html>
        <h1>hello</h1>
    </html>"""