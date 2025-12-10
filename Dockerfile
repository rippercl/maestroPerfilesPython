# Usamos una imagen oficial de Python como base
#FROM python:3.9-slim

FROM python:3.12.2

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    gcc \
    git \
    libjpeg-dev \
    zlib1g-dev \
    cron \
    && apt-get clean

# Instalar Microsoft ODBC Driver
RUN apt-get update && apt-get install -y gnupg2 curl apt-transport-https
RUN curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
RUN curl https://packages.microsoft.com/config/debian/11/prod.list > /etc/apt/sources.list.d/mssql-release.list
RUN apt-get update && ACCEPT_EULA=Y apt-get install -y msodbcsql17 unixodbc-dev

# Configurar el directorio de trabajo
WORKDIR /app

# Copiar e instalar dependencias de Python
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copiar los archivos del proyecto
COPY . /app/


# Exponer el puerto en el que Flask se ejecutará
EXPOSE 80

# Comando para ejecutar la aplicación Flask
CMD ["python", "app.py"]


