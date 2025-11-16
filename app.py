from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)

# السماح للفرونت يتكلم مع السيرفر (خليها مفتوحة مؤقتًا)
CORS(app, resources={r"/api/*": {"origins": "*"}})

DATA_FILE = "saved_users.json"


def load_users():
    """قراءة المستخدمين من الملف، ولو مش موجود يرجّع list فاضية."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # لو الملف مبوظ نرجع list فاضية
        return []


def save_users(users):
    """حفظ المستخدمين في الملف."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)


@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    name = data.get("fullName", "").strip()
    phone = data.get("phone", "").strip()
    email = data.get("email", "").strip()

    if not name or not phone:
        return jsonify({"ok": False, "message": "الاسم ورقم الموبايل مطلوبين"}), 400

    users = load_users()

    # تقدر تحط هنا check لو مش عايز تكرار نفس الرقم
    users.append(
        {
            "name": name,
            "phone": phone,
            "email": email,
        }
    )

    save_users(users)

    return jsonify({"ok": True, "message": "تم التسجيل بنجاح", "count": len(users)}), 201


@app.route("/api/users", methods=["GET"])
def list_users():
    """بس علشان تقدر تشوف الداتا اللي متخزنة."""
    users = load_users()
    return jsonify({"ok": True, "users": users})


@app.route("/", methods=["GET"])
def root():
    return jsonify({"status": "BaccHub backend is running"})


if __name__ == "__main__":
    # في Render هيستخدم PORT مختلف، بس كده كويس لوكال
    app.run(host="0.0.0.0", port=5000, debug=True)
