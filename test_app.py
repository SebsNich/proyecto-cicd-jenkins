from app import app, suma


def test_suma():
    assert suma(2, 3) == 5


def test_inicio():
    respuesta = app.test_client().get("/")
    assert respuesta.status_code == 200
    assert "CI/CD" in respuesta.get_json()["mensaje"]


def test_ruta_suma():
    respuesta = app.test_client().get("/suma?a=4&b=6")
    assert respuesta.get_json()["resultado"] == 10


def test_suma_sin_parametros():
    respuesta = app.test_client().get("/suma")
    assert respuesta.status_code == 400
