import requests

app = Flask(__name__)

API_KEY = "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"
HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>HyGPT</title>

<style>

*{
    box-sizing:border-box;
}

body{
    margin:0;
    background:#0b0f14;
    color:white;
    font-family:Arial,sans-serif;
}

.header{
    height:60px;
    display:flex;
    align-items:center;
    justify-content:center;
    background:#111827;
    border-bottom:1px solid #1f2937;
    color:#00ffcc;
    font-size:22px;
    font-weight:bold;
}

.chat{
    height:calc(100vh - 130px);
    overflow-y:auto;
    padding:15px;
}

.message{
    display:flex;
    margin:15px 0;
}

.user-wrap{
    justify-content:flex-end;
}

.bot-wrap{
    justify-content:flex-start;
}

.avatar{
    width:38px;
    height:38px;
    border-radius:50%;
    display:flex;
    align-items:center;
    justify-content:center;
    margin-right:10px;
    font-size:18px;
}

.bot-avatar{
    background:#00ffcc;
    color:black;
}

.user-avatar{
    background:#2563eb;
}

.bubble{
    max-width:75%;
    padding:12px;
    border-radius:15px;
    word-wrap:break-word;
}

.user{
    background:#2563eb;
}

.bot{
    background:#1f2937;
    border:1px solid #00ffcc;
}

.input-area{
    position:fixed;
    bottom:0;
    width:100%;
    background:#111827;
    padding:10px;
    display:flex;
    gap:10px;
}

input{
    flex:1;
    padding:15px;
    border:none;
    outline:none;
    border-radius:12px;
    background:#1f2937;
    color:white;
}

button{
    border:none;
    border-radius:12px;
    background:#00ffcc;
    color:black;
    font-weight:bold;
    padding:0 20px;
}

.typing{
    color:#00ffcc;
    padding:10px;
}

</style>
</head>

<body>

<div class="header">
    HyGPT
</div>

<div id="chat" class="chat"></div>

<div class="input-area">
    <input id="msg" placeholder="Nhắn tin với HyGPT...">
    <button onclick="send()">Gửi</button>
</div>

<script>
const input = document.getElementById("msg");

input.addEventListener("keypress",function(e){
    if(e.key==="Enter"){
        send();
    }
});

async function send(){

    let text=input.value.trim();

    if(!text) return;

    let chat=document.getElementById("chat");

    chat.innerHTML += `
    <div class="message user-wrap">
        <div class="bubble user">${text}</div>
    </div>
    `;

    input.value="";

    chat.innerHTML += `
    <div class="message bot-wrap" id="loading">
        <div class="avatar bot-avatar">🤖</div>
        <div class="bubble bot typing">
            Đang suy nghĩ...
        </div>
    </div>
    `;

    chat.scrollTop=chat.scrollHeight;

    const r=await fetch("/chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            msg:text
        })
    });

    const data=await r.json();

    document.getElementById("loading").remove();

    chat.innerHTML += `
    <div class="message bot-wrap">
        <div class="avatar bot-avatar">🤖</div>
        <div class="bubble bot">
            ${data.reply}
        </div>
    </div>
    `;

    chat.scrollTop=chat.scrollHeight;
}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():


    msg = request.json["msg"]

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model":"openai/gpt-oss-20b",
            "messages":[
                {"role":"user","content":msg}
            ]
        }
    )

    data = response.json()

    reply = data["choices"][0]["message"]["content"]

    return jsonify({"reply":reply})

app.run(host="0.0.0.0", port=5000)

