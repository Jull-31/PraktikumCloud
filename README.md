# Item API

Aplikasi REST API sederhana untuk Tugas Praktikum Integrasi Docker,
Container Orchestration, dan CI/CD — Mata Kuliah Cloud Computing.

Aplikasi dibuat menggunakan **Python (Flask)** dan menyediakan endpoint
CRUD sederhana untuk data "item", ditambah endpoint health check.

## Struktur Proyek

```
item-api/
├── source-code/
│   ├── app.py
│   └── requirements.txt
├── tests/
│   ├── test_app.py
│   └── requirements-test.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
└── .github/
    └── workflows/
        └── ci.yml
```

## Endpoint

| Method | Endpoint         | Deskripsi                        |
|--------|------------------|-----------------------------------|
| GET    | `/health`        | Cek status aplikasi              |
| GET    | `/items`         | Ambil semua item                 |
| POST   | `/items`         | Tambah item baru (`{"name": ""}`)|
| GET    | `/items/<id>`    | Ambil item berdasarkan id        |

## Menjalankan Secara Lokal (tanpa Docker)

```bash
cd source-code
pip install -r requirements.txt
python app.py
```

Aplikasi berjalan di `http://localhost:5000`.

## Menjalankan Automated Test

```bash
pip install -r tests/requirements-test.txt
pytest tests/
```

## Menjalankan dengan Docker

```bash
docker build -t item-api:v1 .
docker run -d --name item-api -p 8080:5000 item-api:v1
```

Aplikasi dapat diakses di `http://localhost:8080/health`.

## Menjalankan dengan Docker Compose

```bash
docker compose up -d
docker compose ps
docker compose down
```

## CI/CD (GitHub Actions)

Setiap push atau pull request ke branch `main` akan otomatis:
1. Checkout source code
2. Install dependency
3. Menjalankan automated test (`pytest`)
4. Build Docker image

Lihat konfigurasi lengkap di `.github/workflows/ci.yml`.
