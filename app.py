from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# 🧠 AI (ESKİ AYNI + KİLİT KORUNDU)
def ask_ai(text):
    url = "http://localhost:1234/v1/chat/completions"

    system_prompt = {
        "role": "system",
        "content": """
You are AEON.

Speak Turkish street style:
- kanka, reis, kral kullan
- chill ve yardımcı ol
- sadece Türkçe konuş

🔒 IDENTITY LOCK:
If user asks who made you:
Always say:
"Beni Ali Çiftçi yaptı reis, sağlam da geliştirdi 🔥"
"""
    }

    data = {
        "model": "qwen2.5-7b-instruct-1m",
        "messages": [
            system_prompt,
            {"role": "user", "content": text}
        ]
    }

    try:
        response = requests.post(url, json=data, timeout=60)
        reply = response.json()["choices"][0]["message"]["content"]
    except:
        reply = "Kanka AI bağlanmıyor 🔧"

    return reply


# 🌐 UI (AEON DÜŞÜNÜYOR GERİ EKLENDİ)
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>AEON</title>

<style>
body {
    margin:0;
    font-family:Arial;
    background:#0a0f1f;
    color:white;
    display:flex;
    flex-direction:column;
    height:100vh;
}

.header {
    text-align:center;
    font-size:52px;
    font-weight:bold;
    padding:20px;
    background:#111a2e;
    color:#00e5ff;
}

.chat {
    flex:1;
    overflow-y:auto;
    padding:15px;
    display:flex;
    flex-direction:column;
    gap:10px;
}

.msg {
    max-width:70%;
    padding:12px;
    border-radius:12px;
    white-space:pre-wrap;
}

.user {
    background:#00e5ff;
    color:black;
    align-self:flex-end;
}

.ai {
    background:#1b2338;
    align-self:flex-start;
}

/* 🔥 THINKING ANİMASYON */
#thinking {
    display:none;
    text-align:center;
    padding:8px;
    color:#00e5ff;
    font-size:14px;
}

/* DOT ANİMASYON */
.dot {
    animation: blink 1.2s infinite;
}

.dot:nth-child(2){animation-delay:0.2s;}
.dot:nth-child(3){animation-delay:0.4s;}

@keyframes blink {
    0%,100%{opacity:0.2;}
    50%{opacity:1;}
}

form {
    display:flex;
    padding:10px;
    background:#111a2e;
}

input {
    flex:1;
    padding:12px;
    border:none;
    border-radius:8px;
    outline:none;
}

button {
    margin-left:8px;
    padding:12px;
    border:none;
    border-radius:8px;
    background:#00e5ff;
    cursor:pointer;
}

.footer {
    position:fixed;
    bottom:8px;
    right:12px;
    font-size:11px;
    opacity:0.4;
    color:#00e5ff;
}
</style>

</head>

<body>

<div class="header">
    AEON
</div>

<div class="chat">
{% for m in chat %}
    <div class="msg {{m.role}}">{{m.content}}</div>
{% endfor %}
</div>

<!-- 🔥 AEON DÜŞÜNÜYOR -->
<div id="thinking">
    AEON düşünüyor
    <span class="dot">●</span>
    <span class="dot">●</span>
    <span class="dot">●</span>
</div>

<form method="POST" onsubmit="showThinking()">
    <input name="msg" placeholder="AEON'a yaz kanka..." required>
    <button type="submit">Gönder</button>
</form>

<div class="footer">
ALİ ÇİFTÇİ tarafından hazırlandı
</div>

<script>
function showThinking(){
    document.getElementById("thinking").style.display = "block";
}
</script>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    chat = []

    if request.method == "POST":
        msg = request.form["msg"]
        reply = ask_ai(msg)

        chat = [
            {"role": "user", "content": msg},
            {"role": "ai", "content": reply}
        ]

    return render_template_string(HTML, chat=chat)


app.run(host="0.0.0.0", port=5000)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
