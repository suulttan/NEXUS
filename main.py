from flask import Flask, render_template_string, make_response, request
import sqlite3
import uuid

app = Flask(__name__)
DB = "visitors.db"

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("CREATE TABLE IF NOT EXISTS visitors (id TEXT PRIMARY KEY)")

init_db()

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>S7LYYY</title>

<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Inter:wght@700;900&display=swap');

* {
    margin:0;
    padding:0;
    box-sizing:border-box;
}

html {
    scroll-behavior:smooth;
}

body {
    background:#050812;
    color:#fff;
    font-family:Cairo,sans-serif;
    overflow-x:hidden;
}

body::before {
    content:"";
    position:fixed;
    inset:0;
    pointer-events:none;
    z-index:-2;
    background:
    radial-gradient(circle at 20% 20%,rgba(0,110,255,.14),transparent 40%),
    radial-gradient(circle at 80% 70%,rgba(0,200,255,.08),transparent 40%);
}

#stars {
    position:fixed;
    inset:0;
    pointer-events:none;
    z-index:-1;
}

.container {
    width:90%;
    max-width:1100px;
    margin:auto;
}

/* NAV */

nav {
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:25px 0;
}

.logo {
    font-family:Inter,sans-serif;
    font-size:24px;
    font-weight:900;
    letter-spacing:3px;
}

.logo span {
    color:#60a5fa;
}

nav a {
    text-decoration:none;
    color:#b9c7da;
    transition:.3s;
}

nav a:hover {
    color:#60a5fa;
}

.nav-btn {
    border:1px solid #23476c;
    padding:9px 17px;
    border-radius:12px;
    background:#101d32;
    font-size:13px;
}

/* HERO */

.hero {
    min-height:650px;
    display:flex;
    align-items:center;
    position:relative;
}

.hero-content {
    max-width:800px;
}

.badge {
    display:inline-block;
    padding:9px 15px;
    border:1px solid #24466c;
    border-radius:50px;
    background:#101d32;
    color:#8cc6ff;
    font-size:12px;
    margin-bottom:25px;
    animation:float 4s ease-in-out infinite;
}

.hero h1 {
    font-size:clamp(50px,8vw,100px);
    line-height:1.25;
    font-weight:900;
}

.hero h1 span {
    color:#60a5fa;
    text-shadow:0 0 40px rgba(59,130,246,.3);
}

.hero p {
    color:#95a7bf;
    font-size:15px;
    line-height:2.2;
    max-width:550px;
    margin-top:20px;
}

.buttons {
    display:flex;
    flex-wrap:wrap;
    gap:13px;
    margin-top:30px;
}

.btn {
    display:inline-flex;
    align-items:center;
    justify-content:center;
    gap:10px;
    text-decoration:none;
    color:white;
    padding:13px 22px;
    border-radius:13px;
    border:1px solid #29476b;
    background:#111d31;
    cursor:pointer;
    font-family:Cairo,sans-serif;
    transition:.3s;
}

.btn:hover {
    transform:translateY(-5px);
    border-color:#60a5fa;
    box-shadow:0 8px 30px rgba(59,130,246,.15);
}

.blue {
    background:#2563eb;
    border-color:#2563eb;
}

.floating {
    position:absolute;
    left:10%;
    top:30%;
    font-size:65px;
    animation:float 5s ease-in-out infinite;
    filter:drop-shadow(0 0 20px rgba(96,165,250,.2));
}

.floating2 {
    position:absolute;
    left:20%;
    bottom:20%;
    font-size:25px;
    animation:float 4s ease-in-out infinite;
}

/* SECTIONS */

section {
    padding:75px 0;
}

.section-label {
    color:#60a5fa;
    font-family:Inter,sans-serif;
    font-size:11px;
    letter-spacing:4px;
    margin-bottom:15px;
}

.section-title {
    font-size:30px;
    font-weight:900;
    margin-bottom:25px;
}

/* FUN BOXES */

.fun-grid {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
}

.fun-box {
    background:linear-gradient(145deg,#111e33,#080e1a);
    border:1px solid #1e3857;
    border-radius:22px;
    padding:30px;
    transition:.4s;
    cursor:default;
    position:relative;
    overflow:hidden;
}

.fun-box:hover {
    transform:translateY(-8px) rotate(-1deg);
    border-color:#60a5fa;
    background:linear-gradient(145deg,#142744,#09111e);
}

.fun-box .emoji {
    font-size:35px;
    margin-bottom:18px;
    display:block;
    transition:.4s;
}

.fun-box:hover .emoji {
    transform:rotate(12deg) scale(1.2);
}

.fun-box h3 {
    font-size:17px;
    margin-bottom:12px;
}

.fun-box p {
    color:#90a4bd;
    line-height:2;
    font-size:13px;
}

/* RANDOM */

.random-box {
    background:linear-gradient(135deg,#10203a,#080e19);
    border:1px solid #24466c;
    border-radius:24px;
    padding:35px;
    text-align:center;
    overflow:hidden;
}

.random-box h2 {
    margin-bottom:15px;
}

.random-box p {
    color:#94a3b8;
    line-height:2;
    margin-bottom:20px;
}

.random-result {
    font-size:18px;
    color:#60a5fa;
    font-weight:800;
    min-height:40px;
    margin-top:20px;
}

/* E1F */

.e1f-box {
    background:linear-gradient(145deg,#101d32,#070d18);
    border:1px solid #203b5b;
    border-radius:24px;
    padding:35px;
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:20px;
    transition:.4s;
}

.e1f-box:hover {
    border-color:#60a5fa;
    transform:translateY(-4px);
}

.e1f-logo {
    font-family:Inter,sans-serif;
    font-weight:900;
    font-size:55px;
    letter-spacing:8px;
    color:#60a5fa;
    text-shadow:0 0 25px rgba(96,165,250,.2);
}

.e1f-box p {
    color:#94a3b8;
    line-height:2;
}

/* QURAN */

.music-box {
    border:1px solid #264769;
    border-radius:24px;
    background:linear-gradient(145deg,#12213a,#070d18);
    padding:30px;
    overflow:hidden;
}

.music-head {
    display:flex;
    align-items:center;
    gap:20px;
    margin-bottom:25px;
}

.album {
    width:75px;
    height:75px;
    flex-shrink:0;
    border-radius:20px;
    display:flex;
    justify-content:center;
    align-items:center;
    font-size:30px;
    background:linear-gradient(135deg,#174a89,#09111e);
    animation:float 4s infinite;
}

.music-head p {
    color:#94a3b8;
    font-size:13px;
    line-height:2;
}

.music-head h3 {
    font-size:17px;
}

.music-btn {
    width:100%;
    border:none;
    cursor:pointer;
    font-size:15px;
}

/* CONTACT */

.contact {
    text-align:center;
    background:linear-gradient(145deg,#11213a,#080e18);
    border:1px solid #264769;
    border-radius:25px;
    padding:40px 25px;
}

.contact p {
    color:#94a3b8;
    line-height:2;
    margin:15px 0 25px;
}

.contact-links {
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:15px;
}

/* COUNTER */

.counter {
    text-align:center;
    border:1px solid #1d3856;
    background:#0b1422;
    border-radius:20px;
    margin-top:25px;
    padding:25px;
}

.count {
    font-family:Inter,sans-serif;
    font-size:40px;
    font-weight:900;
    color:#60a5fa;
    margin:12px 0;
}

/* FOOTER */

footer {
    border-top:1px solid #15263b;
    padding:30px 0;
    text-align:center;
    color:#71839b;
    font-size:12px;
}

footer span {
    color:#60a5fa;
}

/* ANIMATION */

@keyframes float {
    0%,100% {transform:translateY(0)}
    50% {transform:translateY(-12px)}
}

/* MOBILE */

@media(max-width:800px) {
    .fun-grid {
        grid-template-columns:1fr;
    }

    .floating,.floating2 {
        display:none;
    }

    .hero {
        min-height:550px;
    }

    .e1f-box {
        flex-direction:column;
        text-align:center;
    }

    nav .nav-btn {
        display:none;
    }
}

@media(max-width:500px) {
    .hero h1 {
        font-size:50px;
    }

    .section-title {
        font-size:25px;
    }
}
</style>
</head>

<body>

<canvas id="stars"></canvas>

<div class="container">

<nav>
    <div class="logo">S7L<span>YYY</span></div>
    <a class="nav-btn" href="#contact">وين تلقاني؟ ↗</a>
</nav>

<!-- HERO -->

<header class="hero">

    <div class="hero-content">

        <div class="badge">
            ✦ دخلت؟ خلاص لا تطلع بسرعة
        </div>

        <h1>
            YO,<br>
            I'M <span>SULTAN</span>
        </h1>

        <p>
            هذا الموقع مب مشروع تخرج ولا شركة 😂
            بس مكان خاص فيني، فيه أشياء على مزاجي
            وشوية حركات ما لها داعي بس حلوة.
        </p>

        <div class="buttons">
            <a href="https://www.tiktok.com/@s7lyyy"
               target="_blank"
               class="btn blue">
                🎵 ادخل تيك توك
            </a>

            <a href="#music" class="btn">
                📖 القرآن الكريم
            </a>
        </div>

    </div>

    <div class="floating">💎</div>
    <div class="floating2">⚡</div>

</header>

<!-- RANDOM FUN -->

<section>

    <div class="section-label">JUST FOR FUN</div>
    <h2 class="section-title">✦ لا تسأل ليش</h2>

    <div class="fun-grid">

        <div class="fun-box">
            <span class="emoji">🫠</span>
            <h3>الجدول الرسمي</h3>
            <p>
                أصحى، ألعب، أسهر،
                أقول بنام، وأسهر زيادة.
            </p>
        </div>

        <div class="fun-box">
            <span class="emoji">🧠</span>
            <h3>مستوى التفكير</h3>
            <p>
                عندي 1000 فكرة،
                وتنفيذ ولا وحدة للحين.
            </p>
        </div>

        <div class="fun-box">
            <span class="emoji">🕹️</span>
            <h3>لا تزعجني</h3>
            <p>
                إذا كنت داخل قيم،
                لا تسألني وينك 😂
            </p>
        </div>

        <div class="fun-box">
            <span class="emoji">🎨</span>
            <h3>الدساين</h3>
            <p>
                للحين أتعلم،
                بس الستايل موجود لا تخاف.
            </p>
        </div>

        <div class="fun-box">
            <span class="emoji">👀</span>
            <h3>أنت الحين</h3>
            <p>
                قاعد تقرأ هالكلام
                وما عندك شي تسويه شكلك.
            </p>
        </div>

    </div>

</section>

<!-- RANDOM BUTTON -->

<section>

    <div class="random-box">

        <h2>😂 اضغط وشوف وش يطلع لك</h2>

        <p>
            زر ما له فايدة،
            بس دامك وصلت اضغط.
        </p>

        <button class="btn blue"
                onclick="randomText()">
            اضغط هنا 💥
        </button>

        <div class="random-result" id="result"></div>

    </div>

</section>

<!-- E1F -->

<section>

    <div class="section-label">FIVEM</div>
    <h2 class="section-title">✦ E1F</h2>

    <div class="e1f-box">

        <div>
            <p>
                جزء من عالم فايف إم،
                واسم له مكانه عندي.
            </p>

            <h2 style="margin-top:15px;">
                FiveM Life
            </h2>
        </div>

        <div class="e1f-logo">E1F</div>

    </div>

</section>

<!-- QURAN -->

<section id="music">

    <div class="section-label">QURAN</div>
    <h2 class="section-title">✦ آيات تريح القلب</h2>

    <div class="music-box">

        <div class="music-head">

            <div class="album">📖</div>

            <div>
                <h3>سورة المؤمنون</h3>
                <p>
                    محمد اللحيدان<br>
                    تلاوة تريح القلب
                </p>
            </div>

        </div>

        <a class="btn blue music-btn"
           href="https://www.youtube.com/results?search_query=شاهد+كيف+قرأ+محمد+اللحيدان+سورة+المؤمنون"
           target="_blank"
           rel="noopener noreferrer">
            ▶ استمع على يوتيوب
        </a>

    </div>

</section>

<!-- CONTACT -->

<section id="contact">

    <div class="section-label">SOCIALS</div>

    <div class="contact">

        <h2>✦ خلاص عرفتني؟</h2>

        <p>
            إذا تبي تلقاني،
            هذي الأماكن اللي أكون فيها.
        </p>

        <div class="contact-links">

            <a href="https://www.tiktok.com/@s7lyyy"
               target="_blank"
               class="btn blue">
                🎵 TikTok | s7lyyy
            </a>

            <a href="https://discord.com"
               target="_blank"
               class="btn">
                💬 Discord | su6l
            </a>

        </div>

    </div>

    <div class="counter">

        <div style="font-size:25px;">👀</div>

        <p>عدد زوار الموقع</p>

        <div class="count">{{ visitors }}</div>

        <p style="color:#94a3b8;font-size:12px;">
            لا تنكر، أنت واحد منهم 😂
        </p>

    </div>

</section>

<footer>
    MADE BY <span>S7LYYY</span> | DON'T TAKE IT TOO SERIOUS ✦
</footer>

</div>

<script>

/* RANDOM BUTTON */

const jokes = [
    "مبروك ضغطت زر ما له فايدة 😂",
    "الحين وش استفدت؟",
    "شكلك طفشان أكثر مني.",
    "خلاص يكفي ضغط.",
    "ما عندي جائزة بس عندي موقع.",
    "E1F ⚡",
    "S7LYYY مر من هنا.",
    "أنت رسميًا من جماعة الموقع.",
    "روح اشرب ماي.",
    "باقي تقرأ؟ أسطورة."
];

function randomText() {
    const text = jokes[Math.floor(Math.random()*jokes.length)];
    document.getElementById("result").innerText = text;
}

/* PARTICLES */

const canvas = document.getElementById("stars");
const ctx = canvas.getContext("2d");

let stars = [];

function resizeCanvas() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}

resizeCanvas();
window.addEventListener("resize", resizeCanvas);

for(let i=0; i<90; i++) {

    stars.push({
        x:Math.random()*window.innerWidth,
        y:Math.random()*window.innerHeight,
        size:Math.random()*2+0.4,
        speed:Math.random()*0.5+0.1
    });

}

function animateStars() {

    ctx.clearRect(0,0,canvas.width,canvas.height);

    stars.forEach(star => {

        star.y -= star.speed;

        if(star.y < 0) {
            star.y = canvas.height;
            star.x = Math.random()*canvas.width;
        }

        ctx.beginPath();
        ctx.arc(star.x,star.y,star.size,0,Math.PI*2);
        ctx.fillStyle = "rgba(96,165,250,.65)";
        ctx.fill();

    });

    requestAnimationFrame(animateStars);
}

animateStars();

</script>

</body>
</html>
"""

@app.route("/")
def home():

    visitor_id = request.cookies.get("visitor_id") or str(uuid.uuid4())

    with sqlite3.connect(DB) as con:

        exists = con.execute(
            "SELECT 1 FROM visitors WHERE id=?",
            (visitor_id,)
        ).fetchone()

        if not exists:
            con.execute(
                "INSERT INTO visitors VALUES (?)",
                (visitor_id,)
            )

        visitors = con.execute(
            "SELECT COUNT(*) FROM visitors"
        ).fetchone()[0]

    response = make_response(
        render_template_string(HTML, visitors=visitors)
    )

    response.set_cookie(
        "visitor_id",
        visitor_id,
        max_age=31536000
    )

    return response

if __name__ == "__main__":
    app.run(debug=True, port=5000)