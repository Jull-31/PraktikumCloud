# Base image
FROM python:3.11-slim

# Working directory di dalam container
WORKDIR /app

# Salin dan install dependency terlebih dahulu (memanfaatkan Docker cache)
COPY source-code/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Salin source code aplikasi
COPY source-code/ .

# Port yang digunakan aplikasi
EXPOSE 5000

# Perintah untuk menjalankan aplikasi
CMD ["python", "app.py"]
