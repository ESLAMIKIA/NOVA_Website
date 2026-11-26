"""
Beautiful one-file Python website
Run: python app.py
Then open: http://127.0.0.1:8000
No external Python packages required.
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
import webbrowser
from threading import Timer

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#090b16">
<title>Nova — Build Beyond</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root{--bg:#090b16;--panel:rgba(255,255,255,.055);--line:rgba(255,255,255,.11);--muted:#a5a9bd;--white:#f7f7ff;--purple:#9b7bff;--cyan:#64e4ed}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--white);font-family:'DM Sans',sans-serif;overflow-x:hidden}
body:before{content:"";position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 15% 10%,rgba(112,75,255,.19),transparent 38%),radial-gradient(ellipse at 85% 35%,rgba(40,202,220,.12),transparent 35%);z-index:-2}
.grid{position:fixed;inset:0;z-index:-1;pointer-events:none;opacity:.16;background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:55px 55px;mask-image:linear-gradient(to bottom,black,transparent 85%)}
nav{height:82px;max-width:1160px;margin:auto;padding:0 28px;display:flex;align-items:center;justify-content:space-between}
.logo{font:700 25px 'Space Grotesk';letter-spacing:-1.4px}.logo span{color:var(--cyan)}
.navlinks{display:flex;gap:34px}.navlinks a,.footer a{color:var(--muted);text-decoration:none;font-size:14px;transition:.2s}.navlinks a:hover,.footer a:hover{color:white}
.navbtn,.primary{border:0;border-radius:12px;padding:12px 19px;color:#090b16;background:linear-gradient(110deg,var(--cyan),#b5a0ff);font-weight:700;text-decoration:none;display:inline-flex;align-items:center;gap:9px;box-shadow:0 8px 30px #6e7bff26;transition:.25s;cursor:pointer}.navbtn:hover,.primary:hover{transform:translateY(-3px);box-shadow:0 12px 35px #8c7bff55}
.hero{max-width:1160px;margin:0 auto;padding:105px 28px 90px;display:grid;grid-template-columns:1.08fr .92fr;gap:55px;align-items:center;min-height:650px}
.eyebrow{display:inline-flex;align-items:center;gap:9px;border:1px solid var(--line);background:var(--panel);border-radius:100px;padding:8px 13px;color:#d7d4ff;font-size:12px;letter-spacing:1.2px;text-transform:uppercase}.dot{height:7px;width:7px;border-radius:50%;background:var(--cyan);box-shadow:0 0 13px var(--cyan)}
h1{font:700 clamp(48px,6.2vw,78px)/1.04 'Space Grotesk';letter-spacing:-4.8px;margin:25px 0 22px}h1 .gradient{background:linear-gradient(100deg,#fff 5%,#b4a2ff 48%,#70e8e9 100%);background-clip:text;color:transparent}
.lead{font-size:17px;line-height:1.8;color:var(--muted);max-width:510px;margin-bottom:32px}.actions{display:flex;gap:14px;align-items:center;flex-wrap:wrap}.secondary{padding:12px 19px;border:1px solid var(--line);border-radius:12px;color:#eee;text-decoration:none;background:rgba(255,255,255,.035);transition:.2s}.secondary:hover{background:rgba(255,255,255,.1)}
.note{margin-top:24px;color:#858ba4;font-size:12px}
.visual{height:430px;position:relative;display:grid;place-items:center}.orb{position:absolute;width:300px;height:300px;border-radius:50%;background:linear-gradient(135deg,#a17bff,#4bdce4);filter:blur(1px);opacity:.85;box-shadow:0 0 100px #8c70ff55;animation:float 7s ease-in-out infinite}.orb:after{content:"";position:absolute;inset:2px;border-radius:50%;background:radial-gradient(circle at 32% 25%,#ffffffbd,transparent 17%),radial-gradient(circle at 65% 70%,#3b2a9b,transparent 60%),linear-gradient(140deg,#b59aff,#38cbd6)}
.glass{position:absolute;border:1px solid #ffffff30;background:linear-gradient(145deg,#ffffff20,#ffffff08);backdrop-filter:blur(18px);border-radius:20px;box-shadow:0 25px 70px #0005}.glass.main{width:270px;padding:23px;transform:rotate(-7deg);z-index:2}.glass.top{width:165px;padding:16px;right:0;top:48px;transform:rotate(8deg)}.glass.bottom{width:190px;padding:17px;left:0;bottom:42px;transform:rotate(6deg)}
.mini-label{color:#c1c4d8;font-size:11px;letter-spacing:1px;text-transform:uppercase}.big-number{font:700 42px 'Space Grotesk';margin:10px 0 4px}.bars{display:flex;align-items:end;gap:7px;height:72px;margin-top:18px}.bars i{display:block;flex:1;border-radius:6px 6px 2px 2px;background:linear-gradient(to top,#8f75ff,#65e2e7)}.avatar-row{display:flex;margin-top:13px}.avatar{width:29px;height:29px;border-radius:50%;border:2px solid #26233e;margin-left:-7px;background:linear-gradient(135deg,#8c7bff,#65dce4)}.avatar:first-child{margin-left:0}
section{max-width:1160px;margin:auto;padding:65px 28px}.section-head{text-align:center;max-width:650px;margin:0 auto 38px}.section-head h2{font:700 38px 'Space Grotesk';letter-spacing:-1.8px;margin:0 0 13px}.section-head p{color:var(--muted);line-height:1.7;margin:0}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:17px}.card{padding:27px;border:1px solid var(--line);border-radius:19px;background:linear-gradient(145deg,rgba(255,255,255,.07),rgba(255,255,255,.025));transition:.25s}.card:hover{transform:translateY(-6px);border-color:#a18aff77;background:rgba(255,255,255,.08)}.icon{width:45px;height:45px;border-radius:13px;display:grid;place-items:center;background:linear-gradient(135deg,#9c7aff33,#5ce1e633);font-size:21px}.card h3{font:600 19px 'Space Grotesk';margin:20px 0 9px}.card p{color:var(--muted);font-size:14px;line-height:1.7;margin:0}
.cta{margin:60px auto 90px;max-width:1104px;padding:58px 30px;text-align:center;border:1px solid #a48cff44;border-radius:26px;background:radial-gradient(ellipse at 50% 0%,#9072ff2c,transparent 65%),rgba(255,255,255,.035)}.cta h2{font:700 38px 'Space Grotesk';letter-spacing:-1.8px;margin:0 0 13px}.cta p{color:var(--muted);margin:0 auto 25px;max-width:510px;line-height:1.7}
footer{border-top:1px solid var(--line);padding:28px;display:flex;justify-content:space-between;gap:18px;max-width:1160px;margin:auto;color:#81869e;font-size:12px}
.reveal{opacity:0;transform:translateY(22px);transition:opacity .7s,transform .7s}.reveal.show{opacity:1;transform:none}
@keyframes float{0%,100%{transform:translateY(0) scale(1)}50%{transform:translateY(-18px) scale(1.035)}}
@media(max-width:800px){.navlinks{display:none}.hero{grid-template-columns:1fr;padding-top:70px;gap:10px}.visual{height:360px}.orb{width:240px;height:240px}h1{letter-spacing:-3px}.cards{grid-template-columns:1fr}.section-head h2,.cta h2{font-size:31px}footer{flex-direction:column}}
</style>
</head>
<body>
<div class="grid"></div>
<nav><div class="logo">NOVA<span>.</span></div><div class="navlinks"><a href="#features">Features</a><a href="#about">About</a><a href="#contact">Contact</a></div><a class="navbtn" href="#contact">Let's talk <span>↗</span></a></nav>
<main>
<div class="hero">
 <div class="hero-copy">
  <div class="eyebrow"><span class="dot"></span> A new way to create</div>
  <h1>Build beyond<br><span class="gradient">the ordinary.</span></h1>
  <p class="lead">Big ideas deserve a bold digital home. Discover a cleaner, smarter and more inspiring way to bring your next great idea to life.</p>
  <div class="actions"><a class="primary" href="#features">Explore what we do <span>→</span></a><a class="secondary" href="#about">Discover Nova</a></div>
  <div class="note">✦ Thoughtful design. Meaningful experiences. Endless possibility.</div>
 </div>
 <div class="visual">
  <div class="orb"></div>
  <div class="glass main"><div class="mini-label">Your next chapter</div><div class="big-number">98.6%</div><div style="color:#b9bdd0;font-size:12px">Ideas turned into momentum</div><div class="bars"><i style="height:32%"></i><i style="height:48%"></i><i style="height:41%"></i><i style="height:68%"></i><i style="height:57%"></i><i style="height:85%"></i><i style="height:100%"></i></div></div>
  <div class="glass top"><div class="mini-label">Creative energy</div><div style="font:600 23px 'Space Grotesk';margin-top:9px">On ↗</div><div style="font-size:11px;color:#c1c4d8;margin-top:4px">Ready for what's next</div></div>
  <div class="glass bottom"><div class="mini-label">Made for people</div><div class="avatar-row"><span class="avatar"></span><span class="avatar"></span><span class="avatar"></span><span class="avatar"></span></div><div style="font-size:11px;color:#c1c4d8;margin-top:10px">Ideas grow together.</div></div>
 </div>
</div>
<section id="features" class="reveal"><div class="section-head"><h2>Everything starts with an idea.</h2><p>We bring clarity to complexity and turn ambitious thinking into experiences people love.</p></div>
 <div class="cards">
  <article class="card"><div class="icon">✦</div><h3>Beautiful by design</h3><p>Carefully considered details, confident typography and a visual language that feels unmistakably yours.</p></article>
  <article class="card"><div class="icon">⌘</div><h3>Made to move</h3><p>Responsive layouts and smooth interactions that feel right on phones, tablets and desktops.</p></article>
  <article class="card"><div class="icon">↗</div><h3>Built for what's next</h3><p>A flexible starting point that can grow with your ideas, your audience and your ambitions.</p></article>
 </div>
</section>
<section id="about" class="reveal"><div class="cta"><h2>Make room for what's possible.</h2><p>This is your space to start something remarkable. Replace the words, add your story and make Nova your own.</p><a class="primary" href="#contact">Start your journey <span>→</span></a></div></section>
</main>
<footer id="contact"><span>© 2026 NOVA. Made for what's next.</span><span>hello@example.com &nbsp; · &nbsp; <a href="#top">Back to top ↑</a></span></footer>
<script>
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('show');observer.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>observer.observe(el));
</script>
</body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(HTML.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))
    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    server = HTTPServer(address, Handler)
    print("NOVA website is running at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server.")
    Timer(1, lambda: webbrowser.open("http://127.0.0.1:8000")).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nServer stopped.")
        server.server_close()
