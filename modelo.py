from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from datos import preguntas, etiquetas

# Vectorización del texto
vectorizador = TfidfVectorizer()
X = vectorizador.fit_transform(preguntas)

# Modelo de clasificacion
modelo = LogisticRegression()
modelo.fit(X, etiquetas)

# Función principal del bot
def predecir(texto):
    X_test = vectorizador.transform([texto])
    return modelo.predict(X_test)[0]