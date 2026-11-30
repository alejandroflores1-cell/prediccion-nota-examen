# Usa el modelo entrenado para predecir la nota de un alumno
import pandas as pd
import joblib

modelo = joblib.load("models/modelo.joblib")

horas = float(input("Horas de estudio: "))
asistencia = float(input("Asistencia (0-100): "))
sueno = float(input("Horas de sueño: "))

alumno = pd.DataFrame([[horas, asistencia, sueno]], columns=["horas_estudio", "asistencia", "horas_sueno"])
nota = modelo.predict(alumno)[0]
print(f"La nota predicha es: {nota:.1f}")
