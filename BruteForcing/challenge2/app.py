"""
Challenge 2: The Builder's Dictionary
Port: 5005
Difficulty: 150 pts

Solution: Use gobuster/dirb/ffuf with the provided wordlist.txt to find /vault.
"""
import os
from flask import Flask, render_template_string

app = Flask(__name__)

FLAG = os.environ.get("FLAG_2", "CTF{flag_not_configured}")

HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Builder's Dictionary</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Courier New', monospace;
            background: #0a0a0a;
            color: #c0c0c0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            text-align: center;
            max-width: 650px;
            padding: 40px;
        }
        h1 {
            color: #00ff41;
            font-size: 2em;
            margin-bottom: 20px;
            text-shadow: 0 0 15px rgba(0,255,65,0.3);
        }
        .subtitle { color: #888; margin-bottom: 30px; font-size: 0.9em; }
        .story {
            background: #111;
            border: 1px solid #333;
            border-radius: 8px;
            padding: 25px;
            margin-bottom: 25px;
            line-height: 1.6;
            font-style: italic;
            color: #aaa;
            text-align: left;
        }
        .cmd-box {
            background: #000;
            border: 1px solid #333;
            border-radius: 5px;
            padding: 15px;
            margin: 15px 0;
            text-align: left;
            color: #00ff41;
            font-size: 0.85em;
        }
        .hint { color: #ffaa00; font-size: 0.9em; margin-top: 20px; }
        .badge {
            display: inline-block;
            background: #1a1a2e;
            border: 1px solid #ffaa00;
            color: #ffaa00;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8em;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="badge">CHALLENGE 2 &bull; 150 PTS &bull; MEDIUM</div>
        <h1>&#x1F3D7; The Builder's Dictionary</h1>
                        <div class="story">
            As the settlement expanded, the master architect constructed a secure storage chamber. Unlike the leaders, the architect did not choose an obvious path like <code>/admin</code>, but selected a title recorded in the settlement's architectural wordlist.
            <br><br>
            Download the provided wordlist and use directory brute-forcing tools (such as <code>gobuster</code>, <code>dirb</code>, or <code>ffuf</code>) to discover the architect's chamber.
        </div>
        <div class="cmd-box">
            <span style="color:#888;"># Example command:</span><br>
            gobuster dir -u http://&lt;target&gt;:5005 -w wordlist.txt
        </div>
        <p class="hint">&#x1F4A1; Hint: The wordlist has only 10 words. One of them opens the door.</p>
    </div>
</body>
</html>
"""

VAULT_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Builder's Dictionary</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Courier New', monospace;
            background: #0a0a0a;
            color: #00ff41;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            text-align: center;
            max-width: 600px;
            padding: 40px;
        }
        h1 { font-size: 2em; margin-bottom: 15px; }
        .flag-box {
            background: #111;
            border: 2px solid #00ff41;
            border-radius: 10px;
            padding: 30px;
            margin: 25px 0;
            box-shadow: 0 0 40px rgba(0,255,65,0.2);
        }
        .flag-label { color: #888; margin-bottom: 10px; font-size: 0.9em; }
        .flag {
            font-size: 1.3em;
            color: #00ff88;
            word-break: break-all;
            letter-spacing: 1px;
            user-select: all;
        }
        .congrats { color: #ffaa00; margin-top: 20px; line-height: 1.5; }
        .trophy { font-size: 3em; margin-bottom: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="trophy">&#x1F3C6;</div>
        <h1>&#x1F3D7; The Builder's Dictionary</h1>
        <div class="flag-box">
            <p class="flag-label">YOUR FLAG:</p>
            <p class="flag">{{ flag }}</p>
        </div>
        <p class="congrats">
            Excellent work! Even a short wordlist can crack open a door.
            <br>Imagine what a larger wordlist could find.
        </p>
    </div>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HOME_HTML)


@app.route('/vault')
@app.route('/vault/')
def vault():
    return render_template_string(VAULT_HTML, flag=FLAG)


@app.errorhandler(404)
def not_found(e):
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ff4444;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>404 — Path Not Found</h2><p style="color:#888;">Not a valid path. Use your wordlist!</p></div>
    </body></html>
    """), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005, debug=False)
