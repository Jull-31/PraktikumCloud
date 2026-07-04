"""
Item API - Aplikasi contoh untuk Tugas Praktikum Integrasi
Docker, Container Orchestration, dan CI/CD.

Endpoint:
    GET  /health          -> cek status aplikasi
    GET  /items            -> ambil semua item
    POST /items            -> tambah item baru
    GET  /items/<item_id>  -> ambil satu item berdasarkan id
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Penyimpanan sederhana di memori (cukup untuk keperluan demo tugas)
items = []
next_id = 1


@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.get("/items")
def get_items():
    return jsonify(items), 200


@app.post("/items")
def create_item():
    global next_id
    data = request.get_json(silent=True)

    if not data or "name" not in data:
        return jsonify({"error": "Field 'name' wajib diisi"}), 400

    new_item = {"id": next_id, "name": data["name"]}
    items.append(new_item)
    next_id += 1

    return jsonify(new_item), 201


@app.get("/items/<int:item_id>")
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item tidak ditemukan"}), 404
    return jsonify(item), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
