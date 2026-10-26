"""
Challenge 1: The Obvious Door
Port: 5004
Difficulty: 75 pts (Lite Tier)

Solution: Navigate to /admin to find the flag.
"""
import os
from flask import Flask, render_template_string

app = Flask(__name__)

FLAG = os.environ.get("FLAG_1", "CTF{flag_not_configured}")

HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Settlement Trust System</title>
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
            max-width: 600px;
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
        .hint {
            color: #ffaa00;
            font-size: 0.9em;
            margin-top: 20px;
        }
        .badge {
            display: inline-block;
            background: #1a1a2e;
            border: 1px solid #00ff41;
            color: #00ff41;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8em;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="badge">CHALLENGE 1 &bull; 75 PTS &bull; LITE</div>
        <h1>&#x1F3DB; Settlement Trust System</h1>
        <p class="subtitle">Era II: The Settlement</p>
        <div class="story">
            "The first trust systems required administrators to manage them.
            The settlement's leaders hid their private ledger behind a door,
            but they used the most predictable folder name possible."
            <br><br>
            Your mission: Find the administration panel.
            No tools are needed — just think about what the most common
            admin directory names might be.
        </div>
        <p class="hint">&#x1F4A1; Hint: What's the first thing you'd try if you wanted to find a website's admin panel?</p>
    </div>
</body>
</html>
"""

ADMIN_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Panel — FLAG FOUND!</title>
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
        .congrats {
            color: #ffaa00;
            margin-top: 20px;
            line-height: 1.5;
        }
        .trophy { font-size: 3em; margin-bottom: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="trophy">&#x1F3C6;</div>
        <h1>Admin Panel Discovered!</h1>
        <div class="flag-box">
            <p class="flag-label">YOUR FLAG:</p>
            <p class="flag">{{ flag }}</p>
        </div>
        <p class="congrats">
            Well done! The most obvious door is often left unlocked.
            <br>Always check for common administrative paths.
        </p>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HOME_HTML)


@app.route('/admin')
@app.route('/admin/')
def admin():
    return render_template_string(ADMIN_HTML, flag=FLAG)


@app.route('/administrator')
@app.route('/administrator/')
def administrator():
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ffaa00;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>&#x1F50D; Close, but not quite!</h2><p>This path doesn't exist. Try something shorter and simpler.</p></div>
    </body></html>
    """), 404


@app.route('/login')
@app.route('/login/')
def login():
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ffaa00;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>&#x1F512; Not this one...</h2><p>There is a login system, but the flag isn't here. Think about admin panels.</p></div>
    </body></html>
    """), 404


@app.errorhandler(404)
def not_found(e):
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ff4444;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>404 — Path Not Found</h2><p style="color:#888;">The settlement doesn't have anything here. Keep looking...</p></div>
    </body></html>
    """), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004, debug=False)
