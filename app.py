from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    # Simple validation
    if not name or not email or not message:
        return "All fields are required!"

    # ===============================
    # 🔥 PRINT IN COMMAND PROMPT
    # ===============================
    print("\n===== NEW CONTACT MESSAGE =====")
    print("Name:", name)
    print("Email:", email)
    print("Message:", message)
    print("================================\n")

    return "Message received successfully!"

if __name__ == "__main__":
    app.run(debug=True)
