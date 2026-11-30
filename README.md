# Predicción de la nota de un examen

Proyecto de Machine Learning que predice la nota que sacará un alumno en un examen a partir de sus hábitos de estudio.

## Objetivo
Dado un alumno, estimar su nota (de 0 a 10). Es un problema de **regresión supervisada**, porque la salida es un número.

## Datos
Fichero `data/raw/notas_alumnos.csv`, una fila por alumno:

| Columna | Descripción |
|---|---|
| horas_estudio | Horas de estudio dedicadas al examen |
| asistencia | Porcentaje de clases a las que ha asistido |
| horas_sueno | Horas de sueño la noche anterior |
| nota | Nota obtenida (lo que queremos predecir) |

**Importante:** los datos de este repositorio son un ejemplo generado de forma artificial, solo para poder probar el proyecto. No son alumnos reales.

## Estructura del repositorio
```
prediccion-nota-examen/
├── data/
│   ├── raw/          # datos originales, sin tocar
│   └── processed/    # datos ya limpios
├── notebooks/        # pruebas y análisis
├── src/              # código: entrenar.py y predecir.py
├── models/           # modelo entrenado
├── reports/          # resultados y gráficas
├── docs/             # documentación y decisiones de diseño
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalación
1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv venv`
3. Activarlo (Windows: `venv\Scripts\activate`, Linux/Mac: `source venv/bin/activate`)
4. Instalar las librerías: `pip install -r requirements.txt`

## Entrenamiento
Desde la carpeta principal del proyecto:
```
python src/entrenar.py
```
Carga los datos, entrena una regresión lineal, muestra el error medio y guarda el modelo en `models/modelo.joblib`.

## Predicciones
Una vez entrenado el modelo:
```
python src/predecir.py
```
El programa pide las horas de estudio, la asistencia y las horas de sueño, y muestra la nota predicha.

## Limitaciones
- Pocos datos (40 alumnos), el modelo no es fiable en la práctica.
- Los datos de horas de estudio y sueño dependen de lo que diga cada alumno, así que pueden tener errores.
- Hay factores que no se miden (nervios, dificultad del examen) y que meten ruido.

## Autor
Alejandro Flores Méndez, ILERNA Sevilla, curso de especialización en IA y Big Data.
