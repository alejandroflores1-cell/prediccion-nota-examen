# Entrena un modelo sencillo que predice la nota de un examen
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# 1. Cargar los datos
datos = pd.read_csv("data/raw/notas_alumnos.csv")
print(f"Alumnos cargados: {len(datos)}")

# 2. Separar entradas (X) y lo que queremos predecir (y)
X = datos[["horas_estudio", "asistencia", "horas_sueno"]]
y = datos["nota"]

# 3. Dividir en datos de entrenamiento y de prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Para entrenar: {len(X_train)} alumnos, para probar: {len(X_test)} alumnos")

# 4. Entrenar el modelo
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# 5. Evaluar con los datos de prueba
predicciones = modelo.predict(X_test)
error = mean_absolute_error(y_test, predicciones)
print(f"Error medio del modelo: {error:.2f} puntos de nota")

# 6. Probar con un alumno nuevo
alumno = pd.DataFrame([[6, 90, 7]], columns=["horas_estudio", "asistencia", "horas_sueno"])
nota = modelo.predict(alumno)[0]
print(f"Nota predicha para un alumno que estudia 6h, asiste 90% y duerme 7h: {nota:.1f}")
