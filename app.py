import os
from flask import Flask, render_template, request, jsonify
import openai

app = Flask(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = (
    "You are RozaBot — a friendly concise portfolio assistant for Shekh Roza. "
    "Answer briefly about her skills, projects, experience, and contact."
)

# ✅ Updated Menu (1–8 correct)
MENU_REPLY = (
    "Hi, I'm <b>Shekh Roza</b> <br>"
    "Here are some things you can know about me:<br><br>"
    "1️⃣ Experience<br>"
    "2️⃣ Projects<br>"
    "3️⃣ Studies<br>"
    "4️⃣ Skills<br>"
    "5️⃣ Languages<br>"
    "6️⃣ Certifications 📜<br>"
    "7️⃣ Activities<br>"
    "8️⃣ Resume 📄<br><br>"
    "Please type the number (1–8) to know more!"
)

DETAILED = {
    "1": (
        "<b>Experience </b><br>"
        "• Worked on Flask-based AI projects<br>"
        "• Web Developer Intern at JIPPYMart"
    ),

   "2": (
    "<b>Projects </b><br>"
    "• <a href='https://github.com/roza654/AI-image-Authencition-Model' target='_blank'>Fake Image Detection System (ML + DL)</a><br>"
    "• <a href='https://github.com/roza654/ats-resume-checker' target='_blank'>ATS Resume Checker (NLP)</a><br>"
    "• <a href='https://github.com/roza654/online-auction-system' target='_blank'>Online Auction System (Web App)</a><br>"
    "• <a href='https://github.com/roza654/rozabot' target='_blank'>RozaBot – Portfolio Chatbot</a>"
),

    "3": (
        "<b>Studies 🎓</b><br>"
        "• Bachelor's in Computer Science<br>"
        "• Specialization in AI & Data Science<br>"
        "• Participated in ML Hackathons"
    ),

    "4": (
        "<b>Skills </b><br>"
        "• Python, Flask, HTML, CSS<br>"
        "• Machine Learning & Data Analysis<br>"
        "• Git, SQL, Tableau, Power BI"
    ),

    "5": (
        "<b>Languages </b><br>"
        "• English<br>"
        "• Hindi<br>"
        "• Telugu"
    ),
"6": (
    "<b>Certifications </b><br>"
    "• <a href='https://your-link-1.com' target='_blank'>Web Developer Intern Certificate – JIPPYMart</a><br>"
    "• <a href='https://your-link-2.com' target='_blank'>Machine Learning – Codetantra</a><br>"
    "• <a href='https://your-link-3.com' target='_blank'>Internet of Things – NPTEL</a><br>"
    "• <a href='https://your-link-4.com' target='_blank'>Power BI – Forage</a><br>"
    "• <a href='https://your-link-5.com' target='_blank'>Git & GitHub – Udemy</a>"
),

    "7": (
        "<b>Activities </b><br>"
        "• Building AI & Web projects<br>"
        "• Exploring UI/UX Design<br>"
        "• Participating in Coding Events"
    ),

    "8": (
        "<b>Resume </b><br>"
        "Download here  <a href='https://drive.google.com/file/d/1qZkUXWCL3JRRuSaVOuITsaX0cnuzNXqD/view?usp=drive_link' target='_blank'>View Resume</a>"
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

    # ✅ Greeting
    if u in ["hi", "hello", "hey", "hii", "hi!"]:
        return jsonify({"reply": MENU_REPLY})

    # ✅ FIXED: now supports 1–8
    if u in ["1","2","3","4","5","6","7","8"]:
        return jsonify({"reply": DETAILED[u]})

    # ✅ FIXED mapping
    mapping = {
        "experience": "1",
        "projects": "2", "project": "2",
        "studies": "3", "study": "3",
        "skills": "4",
        "languages": "5",
        "certifications": "6", "certification": "6",
        "activities": "7", "activity": "7",
        "resume": "8", "cv": "8"
    }

    for key, num in mapping.items():
        if key in u:
            return jsonify({"reply": DETAILED[num]})

    # ✅ OpenAI fallback
    if openai.api_key:
        try:
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg}
            ]
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=200,
                temperature=0.7,
            )
            reply_text = resp["choices"][0]["message"]["content"].strip()
            return jsonify({"reply": reply_text})
        except:
            return jsonify({"reply": "⚠️ Error fetching AI response. Try again."})

    # ✅ Better fallback
    fallback = (
        "I can help you explore my portfolio <br><br>"
        "Please choose an option (1–8):<br>"
        "1️⃣ Experience<br>"
        "2️⃣ Projects<br>"
        "3️⃣ Studies<br>"
        "4️⃣ Skills<br>"
        "5️⃣ Languages<br>"
        "6️⃣ Certifications<br>"
        "7️⃣ Activities<br>"
        "8️⃣ Resume"
    )

    return jsonify({"reply": fallback})

if __name__ == "__main__":
    app.run(debug=True)