# Usamos una imagen ligera de Python
FROM python:3.9-slim

# Directorio donde vivirá el código dentro del contenedor
WORKDIR /app

# Instalamos la librería necesaria para Postgres
RUN pip install --no-cache-dir psycopg2-binary

# Copiamos el script al contenedor
COPY ingesta_datos.py .

# Comando para ejecutar el script
CMD ["python", "ingesta_datos.py"]