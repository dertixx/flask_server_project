from flask import Flask, request, jsonify

app = Flask(__name__)

# "База данных" (в памяти)
data = {
    1: {"name": "Alice", "age": 20},
    2: {"name": "Bob", "age": 22}
}

# GET — получить все записи
@app.get("/students")
def get_students():
    return jsonify(data)

# POST — добавить нового студента
@app.post("/students")
def add_student():
    new_id = max(data.keys()) + 1 if data else 1
    new_student = request.json
    data[new_id] = new_student
    return jsonify({"message": "Student added", "id": new_id}), 201

# PUT — обновить данные студента
@app.put("/students/<int:student_id>")
def update_student(student_id):
    if student_id not in data:
        return jsonify({"error": "Student not found"}), 404
    data[student_id].update(request.json)
    return jsonify({"message": "Student updated", "student": data[student_id]})

# DELETE — удалить студента
@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    if student_id not in data:
        return jsonify({"error": "Student not found"}), 404
    deleted = data.pop(student_id)
    return jsonify({"message": "Student deleted", "deleted": deleted})

if __name__ == "__main__":
    app.run(debug=True)