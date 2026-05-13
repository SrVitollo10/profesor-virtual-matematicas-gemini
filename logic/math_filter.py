PALABRAS_MATEMATICAS = [

    "suma",
    "resta",
    "multiplicacion",
    "multiplicación",
    "division",
    "división",
    "fraccion",
    "fracción",
    "ecuacion",
    "ecuación",
    "algebra",
    "álgebra",
    "geometria",
    "geometría",
    "calculo",
    "cálculo",
    "derivada",
    "integral",
    "potencia",
    "raiz",
    "raíz",
    "numero",
    "número",
    "porcentaje",
    "probabilidad",
    "estadistica",
    "estadística",
    "resolver",
    "simplificar",
    "factorizar",
    "despejar",
    "x",
    "y",
    "+",
    "-",
    "*",
    "/",
    "=",
    "√"
]


def es_pregunta_matematica(texto):

    texto = texto.lower()

    for palabra in PALABRAS_MATEMATICAS:

        if palabra in texto:
            return True

    return False