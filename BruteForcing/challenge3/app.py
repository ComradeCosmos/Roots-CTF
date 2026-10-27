"""
Challenge 3: The Forgotten Backup
Port: 5006
Difficulty: 150 pts

Solution: Use gobuster/dirb with a standard wordlist to discover /backup.
The /backup page shows an open directory listing with a downloadable flag file.
"""
import os
from flask import Flask, render_template_string

app = Flask(__name__)

FLAG = os.environ.get("FLAG_3", "CTF{flag_not_configured}")

HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Forgotten Backup</title>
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
        <div class="badge">CHALLENGE 3 &bull; 150 PTS &bull; MEDIUM</div>
        <h1>&#x1F4E6; The Forgotten Backup</h1>
                        <div class="story">
            The settlement's trade guild maintained extensive ledgers of goods, grain, and copper transactions. Before decommissioning an old server, an administrator created an archive backup and forgot to remove it.
            <br><br>
            Perform a directory brute-force scan using standard wordlists to identify the exposed backup directory and examine its contents to retrieve the flag.
        </div>
        <div class="cmd-box">
            <span style="color:#888;"># Example commands:</span><br>
            dirb http://&lt;target&gt;:5006<br>
            gobuster dir -u http://&lt;target&gt;:5006 -w /usr/share/wordlists/dirb/common.txt
        </div>
        <p class="hint">&#x1F4A1; Hint: Think about what developers commonly name their backup folders.</p>
    </div>
</body>
</html>
"""

BACKUP_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Forgotten Backup</title>
    <style>
        body {
            font-family: monospace;
            background: #fff;
            color: #333;
            padding: 20px;
        }
        h1 { margin-bottom: 20px; font-size: 1.3em; }
        hr { border: none; border-top: 1px solid #ccc; margin: 10px 0; }
        table { border-collapse: collapse; }
        td { padding: 4px 20px 4px 0; }
        a { color: #0066cc; text-decoration: none; }
        a:hover { text-decoration: underline; }
        .size { color: #666; }
        .date { color: #888; }
    </style>
</head>
<body>
    <h1>&#x1F4E6; The Forgotten Backup</h1>
    <hr>
    <table>
        <tr>
            <td><a href="/">&#x2B06; Parent Directory</a></td>
            <td class="date"></td>
            <td class="size">-</td>
        </tr>
        <tr>
            <td>&#x1F4C4; <a href="/backup/trade_database.sql">trade_database.sql</a></td>
            <td class="date">2024-03-15 02:30</td>
            <td class="size">4.2K</td>
        </tr>
        <tr>
            <td>&#x1F4C4; <a href="/backup/flag.txt">flag.txt</a></td>
            <td class="date">2024-03-15 02:31</td>
            <td class="size">42B</td>
        </tr>
        <tr>
            <td>&#x1F4C4; <a href="/backup/config_old.ini">config_old.ini</a></td>
            <td class="date">2024-03-14 18:45</td>
            <td class="size">1.1K</td>
        </tr>
    </table>
    <hr>
    <p style="font-size:0.8em;color:#999;">Apache/2.4.41 Server at settlement-trade.local Port 5006</p>
</body>
</html>
"""

FLAG_PAGE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Forgotten Backup</title>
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
        <h1>&#x1F4E6; The Forgotten Backup</h1>
        <div class="flag-box">
            <p class="flag-label">YOUR FLAG:</p>
            <p class="flag">{{ flag }}</p>
        </div>
        <p class="congrats">
            Great find! Unsecured backup directories are a goldmine for attackers.
            <br>Always secure and restrict access to backup folders.
        </p>
    </div>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HOME_HTML)


@app.route('/backup')
@app.route('/backup/')
@app.route('/backups')
@app.route('/backups/')
def backup():
    return render_template_string(BACKUP_HTML)


@app.route('/backup/flag.txt')
def flag_file():
    return render_template_string(FLAG_PAGE_HTML, flag=FLAG)


@app.route('/backup/trade_database.sql')
def trade_db():
    content = """-- Settlement Trade Database Backup
-- Generated: 2024-03-15 02:30:00
-- WARNING: This file contains sensitive trade records

CREATE TABLE trades (
    id INTEGER PRIMARY KEY,
    item VARCHAR(100),
    quantity INTEGER,
    trader_name VARCHAR(100),
    date_of_trade DATE
);

INSERT INTO trades VALUES (1, 'Iron Ore', 500, 'Marcus the Smith', '2024-01-15');
INSERT INTO trades VALUES (2, 'Wheat', 1200, 'Elara the Farmer', '2024-01-20');
INSERT INTO trades VALUES (3, 'Silver Coins', 50, 'Dorian the Merchant', '2024-02-01');
INSERT INTO trades VALUES (4, 'Timber', 300, 'Oak the Woodsman', '2024-02-14');

-- Note: The real treasure is in flag.txt ;)
"""
    return content, 200, {'Content-Type': 'text/plain'}


@app.route('/backup/config_old.ini')
def config_old():
    content = """[server]
hostname = settlement-trade.local
port = 5006
debug = true

[database]
host = localhost
name = trade_db
user = admin
password = settlement_2024

[backup]
auto_backup = true
backup_dir = /backup
; TODO: Restrict public access to this directory!
"""
    return content, 200, {'Content-Type': 'text/plain'}


@app.errorhandler(404)
def not_found(e):
    return render_template_string("""
    <html><body style="background:#0a0a0a;color:#ff4444;font-family:monospace;display:flex;justify-content:center;align-items:center;height:100vh;">
    <div style="text-align:center;"><h2>404 — Path Not Found</h2><p style="color:#888;">Nothing here. Keep scanning the server...</p></div>
    </body></html>
    """), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5006, debug=False)
