# app.py
import os
from flask import Flask, render_template, request, jsonify
import openai

app = Flask(__name__)

# Optional: set OPENAI_API_KEY in environment for AI replies
openai.api_key = os.getenv("OPENAI_API_KEY")

# System prompt if OpenAI is used for open queries
SYSTEM_PROMPT = (
    "You are RozaBot — a friendly concise portfolio assistant for Shekh Roza. "
    "When asked general questions not covered by the menu, answer briefly and helpfully about Shekh Roza's skills, projects, experience, and contact."
)

# Deterministic menu replies (1-6)
MENU_REPLY = (
    "Hi, I'm <b>Shekh Roza</b> 👋<br>"
    "Here are some things you can know about me:<br><br>"
    "1️⃣ Experience<br>"
    "2️⃣ Projects<br>"
    "3️⃣ Studies<br>"
    "4️⃣ Skills<br>"
    "5️⃣ Languages<br>"
    "6️⃣ Activities<br><br>"
    "Please type the number (1–6) to know more!"
)

DETAILED = {
    "1": (
        "<b>Experience 👩‍💻</b><br>"
        "- Worked on Flask-based AI projects<br>"
        "- Integrated Twilio for WhatsApp automation<br>"
        "- Created Fake News Detection system<br>"
        "- Developed Taskify SaaS with Laravel"
    ),
    "2": (
        "<b>Projects 🚀</b><br>"
        "• Fake News Detector (Flask + ML)<br>"
        "• WhatsApp Auto Reply Bot (Twilio + Flask)<br>"
        "• Taskify SaaS (Laravel)<br>"
        "• RozaBot (this portfolio chatbot)"
    ),
    "3": (
        "<b>Studies 🎓</b><br>"
        "- Bachelor's in Computer Science<br>"
        "- Focus on AI & Web Development<br>"
        "- Participated in ML hackathons"
    ),
    "4": (
        "<b>Skills 🧠</b><br>"
        "• Flask, Python, HTML, CSS, JS<br>"
        "• Machine Learning & Data Analysis<br>"
        "• Twilio API Integration<br>"
        "• Laravel (PHP)"
    ),
    "5": (
        "<b>Languages 🌍</b><br>"
        "• English<br>"
        "• Hindi<br>"
        "• Marathi"
    ),
    "6": (
        "<b>Activities 💫</b><br>"
        "- Building creative web apps<br>"
        "- Learning new AI tools<br>"
        "- Participating in coding events<br>"
        "- Exploring UI/UX designs"
    )
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.json or {}
    user_msg = data.get("message", "").strip()
    if not user_msg:
        return jsonify({"reply": "Please type a message."})

    u = user_msg.lower()

    # Greetings -> menu
    if u in ["hi", "hello", "hey", "hii", "hi!"]:
        return jsonify({"reply": MENU_REPLY})

    # If user sent a number 1-6
    if u in ["1","2","3","4","5","6"]:
        return jsonify({"reply": DETAILED[u]})

    # If user wrote full words matching menu
    mapping = {
        "experience": "1", "projects": "2", "project": "2", "studies": "3",
        "study": "3", "skills": "4", "languages": "5", "activities": "6", "activity":"6"
    }
    for key, num in mapping.items():
        if key in u:
            return jsonify({"reply": DETAILED[num]})

    # If none of the above: try OpenAI (if API key exists), else fallback ask to use 1-6
    if openai.api_key:
        try:
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg}
            ]
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=250,
                temperature=0.7,
            )
            reply_text = resp["choices"][0]["message"]["content"].strip()
            return jsonify({"reply": reply_text})
        except Exception as e:
            # fallback message on error
            return jsonify({"reply": "Sorry, I couldn't get a reply right now. Please try again or type a number between 1–6."})
    else:
        # if no OpenAI key, ask user to use the menu
        fallback = (
            "Sorry 😅 I can only answer the menu options right now. "
            "Please reply with a number between <b>1–6</b> to learn about me.<br><br>"
            "1️⃣ Experience<br>2️⃣ Projects<br>3️⃣ Studies<br>4️⃣ Skills<br>5️⃣ Languages<br>6️⃣ Activities"
        )
        return jsonify({"reply": fallback})

if __name__ == "__main__":
    app.run(debug=True)
