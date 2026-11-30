# Decisiones de diseño

- **data/raw y data/processed:** los datos originales nunca se modifican. Lo que se limpia se guarda aparte, así siempre se puede repetir el proceso desde cero.
- **notebooks:** para probar ideas y ver los datos antes de pasarlo a código.
- **src:** el código que se puede ejecutar de principio a fin (entrenar y predecir).
- **models:** el modelo entrenado. Se excluye de Git porque se puede volver a generar y pesa.
- **reports:** gráficas y resultados.
- **docs:** documentación y justificación del diseño.
- **requirements.txt:** para que cualquier persona pueda instalar las mismas librerías.
