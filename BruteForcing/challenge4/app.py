"""
Challenge 4: The Lost Extension
Port: 5007
Difficulty: 175 pts (Harder Settlement)

Solution: Fuzz the file extension for /ledger.FUZZ to find /ledger.old
"""
import os
from flask import Flask, render_template_string

app = Flask(__name__)

FLAG = os.environ.get("FLAG_4", "CTF{flag_not_configured}")

HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Lost Extension</title>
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
        .known-info {
            background: #1a1a2e;
            border: 1px solid #44aaff;
            border-radius: 8px;
            padding: 15px;
            margin: 15px 0;
            color: #44aaff;
            text-align: left;
        }
        .hint { color: #ffaa00; font-size: 0.9em; margin-top: 20px; }
        .badge {
            display: inline-block;
            background: #1a1a2e;
            border: 1px solid #ff4444;
            color: #ff4444;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8em;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="badge">CHALLENGE 4 &bull; 175 PTS &bull; HARD</div>
        <h1>&#x1F4DC; The Lost Extension</h1>
                        <div class="story">
            When the settlement's treasury was audited, officials knew the critical record was stored in a file named <code>ledger</code>. To evade scrutiny, an archivist changed the file extension to an unusual or retired format.
            <br><br>
            You know the resource is located at <code>/ledger.[ext]</code>. Fuzz the file extension using the provided <code>extensions.txt</code> dictionary to recover the original file and claim the flag.
        </div>
        <div class="known-info">
            <strong>&#x2139; Intel:</strong><br>
            &bull; Filename: <code>ledger</code><br>
            &bull; Location: Root directory (<code>/</code>)<br>
            &bull; Extension: <strong>UNKNOWN</strong>
        </div>
        <div class="cmd-box">
            <span style="color:#888;"># Example command:</span><br>
            ffuf -u http://&lt;target&gt;:5007/ledger.FUZZ -w extensions.txt
        </div>
        <p class="hint">&#x1F4A1; Hint: Download extensions.txt from the landing page. Think about common backup/legacy file formats.</p>
    </div>
</body>
</html>
"""

FLAG_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Lost Extension</title>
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
        .ledger-content {
            background: #111;
            border: 1px solid #333;
            border-radius: 8px;
            padding: 20px;
            margin-top: 20px;
            text-align: left;
            color: #aaa;
            font-size: 0.85em;
            line-height: 1.6;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="trophy">&#x1F3C6;</div>
        <h1>&#x1F4DC; The Lost Extension</h1>
        <div class="flag-box">
            <p class="flag-label">YOUR FLAG:</p>
            <p class="flag">{{ flag }}</p>
        </div>
        <div class="ledger-content">
            <strong>== SETTLEMENT MASTER LEDGER (OLD FORMAT) ==</strong><br><br>
            Date: Year of Settlement, Month 3<br>
            Stored grain: 4,200 bushels<br>
            Iron reserves: 120 ingots<br>
            Population: 347 souls<br>
            Treasury: 892 silver coins<br><br>
            <em>-- End of ledger. Flag embedded above. --</em>
        </div>
        <p class="congrats">
            Brilliant! Extension fuzzing is an often-overlooked brute-force technique.
            <br>Old files with legacy extensions can contain sensitive data.
        </p>
    </div>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HOME_HTML)


@app.route('/ledger.old')
def ledger_old():
    return render_template_string(FLAG_HTML, flag=FLAG)


@app.route('/ledger')
def ledger_no_ext():
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ffaa00;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>&#x1F4C4; File Incomplete</h2><p>The ledger file exists, but you need to find its extension.<br>Try: /ledger.&lt;extension&gt;</p></div>
    </body></html>
    """)


@app.route('/ledger.txt')
def ledger_txt():
    return "File not found. The scribes didn't use plain text.", 404


@app.route('/ledger.bak')
def ledger_bak():
    return "File not found. Close — but this isn't it.", 404


@app.errorhandler(404)
def not_found(e):
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ff4444;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>404 — File Not Found</h2><p style="color:#888;">That extension isn't right. Keep fuzzing...</p></div>
    </body></html>
    """), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5007, debug=False)
