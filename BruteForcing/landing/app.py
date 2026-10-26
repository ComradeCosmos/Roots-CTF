"""
CTF Challenge Landing Page
Serves the main dashboard with links to all challenges.
Runs on port 5000.
"""
from flask import Flask, render_template_string

app = Flask(__name__)

LANDING_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CTF: Directory Brute-Forcing Challenges</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Courier New', monospace;
            background: #0a0a0a;
            color: #00ff41;
            min-height: 100vh;
        }
        .container {
            max-width: 1000px;
            margin: 0 auto;
            padding: 40px 20px;
        }
        h1 {
            text-align: center;
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 0 0 20px rgba(0, 255, 65, 0.5);
        }
        .subtitle {
            text-align: center;
            color: #00cc33;
            margin-bottom: 40px;
            font-size: 1.1em;
        }
        .era-banner {
            text-align: center;
            background: linear-gradient(90deg, transparent, rgba(0,255,65,0.1), transparent);
            padding: 15px;
            margin-bottom: 30px;
            border-top: 1px solid #00ff41;
            border-bottom: 1px solid #00ff41;
            font-size: 1.3em;
            letter-spacing: 3px;
        }
        .challenge-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 25px;
        }
        .challenge-card {
            background: #111;
            border: 1px solid #00ff41;
            border-radius: 8px;
            padding: 25px;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }
        .challenge-card::before {
            content: '';
            position: absolute;
            top: 0; left: -100%;
            width: 100%; height: 2px;
            background: linear-gradient(90deg, transparent, #00ff41, transparent);
            transition: left 0.5s ease;
        }
        .challenge-card:hover::before { left: 100%; }
        .challenge-card:hover {
            border-color: #00ff88;
            box-shadow: 0 0 30px rgba(0, 255, 65, 0.15);
            transform: translateY(-2px);
        }
        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        .challenge-name {
            font-size: 1.4em;
            color: #00ff88;
        }
        .points {
            background: #00ff41;
            color: #000;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 0.9em;
        }
        .tier {
            display: inline-block;
            padding: 3px 10px;
            border: 1px solid #ffaa00;
            color: #ffaa00;
            border-radius: 4px;
            font-size: 0.8em;
            margin-bottom: 10px;
        }
        .tier.lite { border-color: #44aaff; color: #44aaff; }
        .tier.medium { border-color: #ffaa00; color: #ffaa00; }
        .tier.hard { border-color: #ff4444; color: #ff4444; }
        .story {
            color: #888;
            font-style: italic;
            margin-bottom: 12px;
            line-height: 1.5;
            border-left: 3px solid #333;
            padding-left: 15px;
        }
        .task {
            color: #ccc;
            margin-bottom: 15px;
            line-height: 1.5;
        }
        .tools {
            color: #ffaa00;
            font-size: 0.9em;
            margin-bottom: 15px;
        }
        .challenge-link {
            display: inline-block;
            background: transparent;
            border: 2px solid #00ff41;
            color: #00ff41;
            padding: 10px 25px;
            text-decoration: none;
            border-radius: 5px;
            transition: all 0.3s ease;
            font-family: 'Courier New', monospace;
            font-weight: bold;
        }
        .challenge-link:hover {
            background: #00ff41;
            color: #000;
        }
        .resources {
            margin-top: 40px;
            background: #111;
            border: 1px solid #444;
            border-radius: 8px;
            padding: 25px;
        }
        .resources h2 {
            color: #ffaa00;
            margin-bottom: 15px;
        }
        .resources a {
            color: #44aaff;
            text-decoration: none;
        }
        .resources a:hover { text-decoration: underline; }
        .resources ul { list-style: none; padding-left: 10px; }
        .resources li { margin-bottom: 8px; }
        .resources li::before { content: '> '; color: #00ff41; }
        .footer {
            text-align: center;
            margin-top: 40px;
            color: #444;
            font-size: 0.8em;
        }
        .quick-start {
            margin-top: 30px;
            background: #0d1117;
            border: 1px solid #333;
            border-radius: 8px;
            padding: 25px;
        }
        .quick-start h2 { color: #00ff88; margin-bottom: 15px; }
        .cmd-block {
            background: #000;
            border: 1px solid #333;
            padding: 12px 15px;
            border-radius: 5px;
            margin: 10px 0;
            overflow-x: auto;
            color: #00ff41;
        }
        .cmd-label { color: #888; font-size: 0.85em; margin-bottom: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>&#x1F6E1; CTF: BRUTE FORCE</h1>
        <p class="subtitle">Directory Brute-Forcing Challenge Series</p>
        <div class="era-banner">ERA II: THE SETTLEMENT</div>

        <div class="challenge-grid">
            <!-- Challenge 1 -->
            <div class="challenge-card">
                <div class="card-header">
                    <span class="challenge-name">1. The Obvious Door</span>
                    <span class="points">75 PTS</span>
                </div>
                <span class="tier lite">LITE TIER</span>
                <p class="story">"The first trust systems required administrators to manage them. The settlement's leaders hid their private ledger, but they used the most predictable folder name possible."</p>
                <p class="task"><strong>Task:</strong> Manually guess the most common administrative directory name. No tools needed — just your browser URL bar.</p>
                <p class="tools">&#x1F6E0; Tools: Browser URL bar only</p>
                <a href="http://localhost:5004" target="_blank" class="challenge-link">LAUNCH &#x2192; :5004</a>
            </div>

            <!-- Challenge 2 -->
            <div class="challenge-card">
                <div class="card-header">
                    <span class="challenge-name">2. The Builder's Dictionary</span>
                    <span class="points">150 PTS</span>
                </div>
                <span class="tier medium">SETTLEMENT</span>
                <p class="story">"We know the architects left an exposed admin path. Our scouts recovered a scrap of parchment with 10 words on it — one of them is the secret path."</p>
                <p class="task"><strong>Task:</strong> Download the provided wordlist.txt (10 entries). Use Gobuster, Dirb, or FFuf with this micro-wordlist to discover the hidden directory.</p>
                <p class="tools">&#x1F6E0; Tools: Gobuster / Dirb / FFuf</p>
                <a href="http://localhost:5005" target="_blank" class="challenge-link">LAUNCH &#x2192; :5005</a>
            </div>

            <!-- Challenge 3 -->
            <div class="challenge-card">
                <div class="card-header">
                    <span class="challenge-name">3. The Forgotten Backup</span>
                    <span class="points">150 PTS</span>
                </div>
                <span class="tier medium">SETTLEMENT</span>
                <p class="story">"Every civilization creates records, and eventually, they need to back them up. Someone copied the trade database to an unprotected folder on the web server."</p>
                <p class="task"><strong>Task:</strong> Use a standard brute-forcing tool with a default wordlist (like dirb's common.txt) to discover the exposed backup directory.</p>
                <p class="tools">&#x1F6E0; Tools: Gobuster / Dirb (with default wordlists)</p>
                <a href="http://localhost:5006" target="_blank" class="challenge-link">LAUNCH &#x2192; :5006</a>
            </div>

            <!-- Challenge 4 -->
            <div class="challenge-card">
                <div class="card-header">
                    <span class="challenge-name">4. The Lost Extension</span>
                    <span class="points">175 PTS</span>
                </div>
                <span class="tier hard">HARDER SETTLEMENT</span>
                <p class="story">"We know the settlement's master ledger is stored in the root folder, and we know the file is called <em>ledger</em>. However, we don't know what format the scribes saved it in."</p>
                <p class="task"><strong>Task:</strong> Instead of brute-forcing a directory name, fuzz the file extension for the known file name 'ledger' (e.g., .txt, .bak, .zip, .pdf, .old).</p>
                <p class="tools">&#x1F6E0; Tools: FFuf / Gobuster</p>
                <a href="http://localhost:5007" target="_blank" class="challenge-link">LAUNCH &#x2192; :5007</a>
            </div>
        </div>

        <div class="quick-start">
            <h2>&#x1F4CB; Quick-Start Command Reference</h2>
            <div class="cmd-label">Gobuster — directory mode with wordlist:</div>
            <div class="cmd-block">gobuster dir -u http://&lt;target-ip&gt;:&lt;port&gt; -w wordlist.txt</div>
            <div class="cmd-label">FFuf — directory fuzzing:</div>
            <div class="cmd-block">ffuf -u http://&lt;target-ip&gt;:&lt;port&gt;/FUZZ -w wordlist.txt</div>
            <div class="cmd-label">FFuf — extension fuzzing:</div>
            <div class="cmd-block">ffuf -u http://&lt;target-ip&gt;:&lt;port&gt;/ledger.FUZZ -w extensions.txt</div>
            <div class="cmd-label">Dirb — with default wordlist:</div>
            <div class="cmd-block">dirb http://&lt;target-ip&gt;:&lt;port&gt;</div>
        </div>

        <div class="resources">
            <h2>&#x1F4E6; Downloadable Resources</h2>
            <ul>
                <li><a href="/download/wordlist.txt">wordlist.txt</a> — Micro-wordlist for Challenge 2 (10 entries)</li>
                <li><a href="/download/common.txt">common.txt</a> — Standard wordlist for Challenge 3 (common web paths)</li>
                <li><a href="/download/extensions.txt">extensions.txt</a> — Common file extensions for Challenge 4</li>
            </ul>
        </div>

        <div class="footer">
            <p>CTF: BRUTE FORCE — Era II: The Settlement &mdash; Directory Brute-Forcing</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(LANDING_HTML)


@app.route('/download/<filename>')
def download(filename):
    from flask import send_from_directory
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if filename in ['wordlist.txt', 'extensions.txt', 'common.txt']:
        return send_from_directory(base_dir, filename, as_attachment=True)
    return "File not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)
