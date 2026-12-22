#Debemos traer la librería de Fast Api
from fastapi import FastAPI
#Creamos una variable para la aplicación.
app = FastAPI()
#Si queremos recibir peticiones, necesitamos métodos con Endpoints.
@app.get("/navidad")
def metodoNavidad():
    #Acciones y bucles
    return "Feliz Navidad!!! jojojojo"
