const express = require('express');
const path = require('path');
const fs = require('fs');

const app = express();
const PORT = process.env.PORT || 5014;

app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use('/public', express.static(path.join(__dirname, 'public')));

// Simple session map
const SESSIONS = new Set();

const VALID_USERS = ['founder@nexusvibe.ai', 'admin_nexus', 'founder', 'admin', 'nexusvibe.ai'];
const VALID_PASSWORDS = ['vibe_2024!', 'vibe_2026!', 'vibe_2025!'];
const FLAG = 'flagfall{N3xuS_V1b3_0s1n7_m4573r}';

// Cookie helper
function parseCookies(req) {
    const list = {};
    const rc = req.headers.cookie;
    if (rc) {
        rc.split(';').forEach(cookie => {
            const parts = cookie.split('=');
            list[parts.shift().trim()] = decodeURI(parts.join('='));
        });
    }
    return list;
}

// -------------------------------------------------------------
// OSINT DISCOVERY ENDPOINTS (Breadcrumbs)
// -------------------------------------------------------------

// robots.txt with subtle reconnaissance clue
app.get('/robots.txt', (req, res) => {
    res.type('text/plain');
    res.send(`User-agent: *
Disallow: /dashboard
Disallow: /api/
# Internal Security Policy: Corporate social announcements published exclusively on Instagram (@nexusvibe.ai).
# Do not leak emergency recovery passcodes in public post media or captions.
`);
});

// security.txt
app.get(['/.well-known/security.txt', '/security.txt'], (req, res) => {
    res.type('text/plain');
    res.send(`Contact: mailto:founder@nexusvibe.ai
Expires: 2027-01-01T00:00:00.000Z
Preferred-Languages: en
Canonical: http://flagfallctf.duckdns.org:5014/.well-known/security.txt
# Public Intelligence Note: Official startup updates & founder timeline available on Instagram: @nexusvibe.ai
`);
});

// -------------------------------------------------------------
// ROUTES
// -------------------------------------------------------------

// 1. Developer Portal Login Page (No direct link!)
app.get('/', (req, res) => {
    const cookies = parseCookies(req);
    if (cookies.nexus_session && SESSIONS.has(cookies.nexus_session)) {
        return res.redirect('/dashboard');
    }

    const html = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="author" content="NexusVibe AI Team (nexusvibe.ai)">
    <meta name="description" content="NexusVibe Neural Core Developer Gateway - Recovery Access">
    <title>NexusVibe // Neural Core Developer Gateway</title>
    <!-- [RECON HINT]: Searching for company breadcrumbs? Check our official corporate social channels matching our apex domain. -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --bg: #0b0f19;
            --card-bg: #111827;
            --accent-cyan: #06b6d4;
            --accent-pink: #ec4899;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border: #1e293b;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: var(--bg);
            color: var(--text-main);
            font-family: 'Space Grotesk', sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
            background-image: 
                radial-gradient(circle at 15% 20%, rgba(6, 182, 212, 0.08) 0%, transparent 40%),
                radial-gradient(circle at 85% 80%, rgba(236, 72, 153, 0.08) 0%, transparent 40%);
        }
        .container {
            width: 100%;
            max-width: 480px;
            padding: 24px;
            margin: auto;
        }
        .card {
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 36px 32px;
            box-shadow: 0 20px 40px -15px rgba(0,0,0,0.7);
            position: relative;
            overflow: hidden;
        }
        .card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, var(--accent-cyan), var(--accent-pink));
        }
        .logo-header {
            text-align: center;
            margin-bottom: 28px;
        }
        .logo-img {
            width: 72px;
            height: 72px;
            border-radius: 50%;
            border: 2px solid var(--accent-cyan);
            margin-bottom: 12px;
        }
        .logo-title {
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: 1px;
            color: #fff;
        }
        .status-badge {
            display: inline-block;
            margin-top: 8px;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-family: 'DM Mono', monospace;
            background: rgba(239, 68, 68, 0.15);
            color: #f87171;
            border: 1px solid rgba(239, 68, 68, 0.3);
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-bottom: 8px;
            font-weight: 500;
        }
        input {
            width: 100%;
            padding: 12px 16px;
            background: #0f172a;
            border: 1px solid var(--border);
            border-radius: 8px;
            color: #fff;
            font-family: 'DM Mono', monospace;
            font-size: 0.95rem;
            transition: all 0.2s;
        }
        input:focus {
            outline: none;
            border-color: var(--accent-cyan);
            box-shadow: 0 0 0 3px rgba(6, 182, 212, 0.2);
        }
        .btn-submit {
            width: 100%;
            padding: 13px;
            background: linear-gradient(90deg, #06b6d4, #0284c7);
            color: #fff;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            font-size: 1rem;
            cursor: pointer;
            transition: transform 0.1s, opacity 0.2s;
            margin-top: 10px;
        }
        .btn-submit:hover { opacity: 0.95; }
        .btn-submit:active { transform: scale(0.99); }
        .error-msg {
            background: rgba(239, 68, 68, 0.15);
            color: #f87171;
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 8px;
            padding: 10px 14px;
            font-size: 0.85rem;
            margin-bottom: 20px;
            display: none;
            font-family: 'DM Mono', monospace;
        }
        .footer {
            padding: 24px;
            text-align: center;
            font-size: 0.85rem;
            color: var(--text-muted);
        }
        .recon-hint {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 16px;
            padding: 8px 16px;
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid var(--border);
            border-radius: 8px;
            font-size: 0.78rem;
            color: var(--text-muted);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <div class="logo-header">
                <img src="/public/images/nexusvibe_avatar.png" alt="NexusVibe" class="logo-img">
                <h1 class="logo-title">NexusVibe Technologies</h1>
                <div class="status-badge"><i class="fa-solid fa-triangle-exclamation"></i> OFFLINE // MAINTENANCE RECOVERY</div>
            </div>

            <div id="errorBox" class="error-msg"></div>

            <form id="loginForm">
                <div class="form-group">
                    <label for="username"><i class="fa-solid fa-user-astronaut"></i> Founder ID / Developer Email</label>
                    <input type="text" id="username" name="username" placeholder="e.g. founder@nexusvibe.ai" required autocomplete="off">
                </div>
                <div class="form-group">
                    <label for="password"><i class="fa-solid fa-key"></i> Emergency Recovery Passcode</label>
                    <input type="password" id="password" name="password" placeholder="••••••••••••" required>
                </div>
                <button type="submit" class="btn-submit"><i class="fa-solid fa-lock-open"></i> Authenticate Gateway</button>
            </form>
        </div>

        <div class="footer">
            <p>NexusVibe Autonomous Systems Inc. &bull; Core Vault v2.4</p>
            <div class="recon-hint">
                <i class="fa-solid fa-satellite-dish" style="color: var(--accent-cyan);"></i>
                <span>Open-Source Intelligence: Official corporate timeline & milestones are published across public social networks.</span>
            </div>
        </div>
    </div>

    <script>
        // Developers: Remember that emergency maintenance credentials must follow the public founding policy
        console.log("%c[NEXUSVIBE OSINT NOTICE]%c Official corporate announcements are archived across public social media platforms.", "color: #06b6d4; font-weight: bold;", "color: #94a3b8;");

        document.getElementById('loginForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const errBox = document.getElementById('errorBox');
            errBox.style.display = 'none';

            const username = document.getElementById('username').value.trim();
            const password = document.getElementById('password').value;

            try {
                const res = await fetch('/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username, password })
                });
                const data = await res.json();
                if (data.success) {
                    window.location.href = data.redirect;
                } else {
                    errBox.textContent = data.message || 'Authentication failed: Invalid credentials.';
                    errBox.style.display = 'block';
                }
            } catch (err) {
                errBox.textContent = 'Server connection error. Please try again.';
                errBox.style.display = 'block';
            }
        });
    </script>
</body>
</html>`;
    res.send(html);
});

// 2. Authentication API
app.post('/api/login', (req, res) => {
    const { username, password } = req.body;
    if (!username || !password) {
        return res.status(400).json({ success: false, message: 'Username and password required.' });
    }

    const cleanUser = username.trim().toLowerCase();
    const cleanPass = password.trim();

    const isUserValid = VALID_USERS.includes(cleanUser);
    const isPassValid = VALID_PASSWORDS.includes(cleanPass);

    if (isUserValid && isPassValid) {
        const token = 'nv_token_' + Math.random().toString(36).substr(2) + Date.now();
        SESSIONS.add(token);
        res.setHeader('Set-Cookie', `nexus_session=${token}; Path=/; HttpOnly; SameSite=Lax`);
        return res.json({ success: true, redirect: '/dashboard' });
    }

    return res.status(401).json({
        success: false,
        message: 'Invalid credentials. Clues are distributed across NexusVibe public intelligence footprint.'
    });
});

// 3. Authenticated Dashboard (The Flag Reward)
app.get('/dashboard', (req, res) => {
    const cookies = parseCookies(req);
    if (!cookies.nexus_session || !SESSIONS.has(cookies.nexus_session)) {
        return res.redirect('/');
    }

    const html = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NexusVibe // Neural Core Vault</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=DM+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --bg: #0b0f19;
            --card-bg: #111827;
            --accent-cyan: #06b6d4;
            --accent-green: #10b981;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border: #1e293b;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: var(--bg);
            color: var(--text-main);
            font-family: 'Space Grotesk', sans-serif;
            min-height: 100vh;
            padding: 30px 20px;
        }
        .header {
            max-width: 900px;
            margin: 0 auto 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border);
            padding-bottom: 20px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 14px;
        }
        .brand img {
            width: 44px;
            height: 44px;
            border-radius: 50%;
            border: 2px solid var(--accent-cyan);
        }
        .brand h2 { font-size: 1.3rem; }
        .btn-logout {
            padding: 8px 16px;
            background: #1e293b;
            color: #e2e8f0;
            border: 1px solid var(--border);
            border-radius: 6px;
            cursor: pointer;
            text-decoration: none;
            font-size: 0.85rem;
            font-family: 'DM Mono', monospace;
            transition: all 0.2s;
        }
        .btn-logout:hover { background: #334155; }
        .main-container {
            max-width: 900px;
            margin: 0 auto;
            display: grid;
            gap: 24px;
        }
        .flag-box {
            background: linear-gradient(135deg, rgba(6, 182, 212, 0.1), rgba(16, 185, 129, 0.1));
            border: 2px solid var(--accent-green);
            border-radius: 12px;
            padding: 28px;
            text-align: center;
            box-shadow: 0 0 30px rgba(16, 185, 129, 0.15);
        }
        .flag-title {
            color: var(--accent-green);
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 2px;
            font-weight: 700;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }
        .flag-value {
            font-family: 'DM Mono', monospace;
            font-size: 1.6rem;
            font-weight: 700;
            color: #fff;
            background: #0f172a;
            padding: 14px 24px;
            border-radius: 8px;
            display: inline-block;
            border: 1px solid var(--border);
            user-select: all;
            letter-spacing: 1px;
        }
        .card-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 20px;
        }
        .info-card {
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 20px;
        }
        .info-card h4 {
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        .info-card p {
            font-family: 'DM Mono', monospace;
            font-size: 0.95rem;
            color: #e2e8f0;
        }
        .logs-box {
            background: #090d16;
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 20px;
            font-family: 'DM Mono', monospace;
            font-size: 0.85rem;
            line-height: 1.6;
            color: #94a3b8;
        }
        .log-entry { margin-bottom: 6px; }
        .log-highlight { color: var(--accent-cyan); }
    </style>
</head>
<body>
    <div class="header">
        <div class="brand">
            <img src="/public/images/nexusvibe_avatar.png" alt="NexusVibe">
            <div>
                <h2>NexusVibe // Autonomous Core</h2>
                <span style="font-size: 0.8rem; color: var(--accent-green); font-family: 'DM Mono', monospace;">● SYSTEM RECOVERED &bull; CLEARANCE: FOUNDER</span>
            </div>
        </div>
        <a href="/logout" class="btn-logout"><i class="fa-solid fa-right-from-bracket"></i> Disconnect</a>
    </div>

    <div class="main-container">
        <div class="flag-box">
            <div class="flag-title"><i class="fa-solid fa-unlock-keyhole"></i> Company Secret Recovered &bull; Target Flag</div>
            <div class="flag-value">${FLAG}</div>
        </div>

        <div class="card-grid">
            <div class="info-card">
                <h4>Authenticated Identity</h4>
                <p>founder@nexusvibe.ai</p>
                <small style="color: #64748b;">Primary Organization Owner</small>
            </div>
            <div class="info-card">
                <h4>Vault Security State</h4>
                <p style="color: var(--accent-green);">ONLINE / DECRYPTED</p>
                <small style="color: #64748b;">SHA-256 HMAC Verified</small>
            </div>
            <div class="info-card">
                <h4>Neural Weights Registry</h4>
                <p>4.8 TB Autonomous Shards</p>
                <small style="color: #64748b;">Snapshot: Oct 2024 - 2026</small>
            </div>
        </div>

        <div class="logs-box">
            <div style="color: #cbd5e1; font-weight: 600; margin-bottom: 10px;">[INCIDENT AUDIT LOG // RESTORATION]</div>
            <div class="log-entry">[2024-10-15 09:20:00] <span class="log-highlight">INIT</span> Genesis node deployed by founder@nexusvibe.ai.</div>
            <div class="log-entry">[2026-10-27 18:42:11] <span class="log-highlight">ALERT</span> Startup systems taken offline by administration.</div>
            <div class="log-entry">[2026-10-28 12:00:00] <span class="log-highlight">OSINT</span> Public digital footprint verified across social endpoints.</div>
            <div class="log-entry">[2026-10-28 20:30:00] <span class="log-highlight">ACCESS</span> Emergency recovery passcode accepted. Vault unlocked.</div>
        </div>
    </div>
</body>
</html>`;
    res.send(html);
});

// 4. Standalone OSINT Social Dossier (Stealth fallback matching @nexusvibe.ai)
app.get('/archive', (req, res) => {
    const html = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NexusVibe Official (@nexusvibe.ai) • Social Footprint Dossier</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --bg: #000000;
            --card: #121212;
            --border: #262626;
            --text-main: #fafafa;
            --text-muted: #a8a8a8;
            --link: #0095f6;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: var(--bg);
            color: var(--text-main);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            min-height: 100vh;
        }
        .nav-bar {
            border-bottom: 1px solid var(--border);
            padding: 14px 20px;
            background: #000;
            position: sticky;
            top: 0;
            z-index: 100;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .nav-title {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            font-size: 1.2rem;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .osint-tag {
            font-size: 0.75rem;
            padding: 2px 8px;
            background: #27272a;
            border-radius: 4px;
            color: #a1a1aa;
            font-family: 'DM Mono', monospace;
        }
        .container {
            max-width: 935px;
            margin: 0 auto;
            padding: 30px 20px;
        }
        .profile-header {
            display: flex;
            gap: 60px;
            align-items: center;
            margin-bottom: 44px;
        }
        .profile-avatar-wrap {
            position: relative;
        }
        .profile-avatar {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            border: 3px solid #333;
            padding: 3px;
            background: #111;
        }
        .profile-info {
            flex: 1;
        }
        .profile-handle {
            font-size: 1.4rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 16px;
        }
        .badge-verified {
            color: #0095f6;
            font-size: 1.1rem;
        }
        .stats-row {
            display: flex;
            gap: 32px;
            margin-bottom: 16px;
            font-size: 1rem;
        }
        .stats-num { font-weight: 600; }
        .bio-block {
            line-height: 1.5;
            font-size: 0.95rem;
        }
        .bio-title { font-weight: 600; }
        .bio-link { color: #e0f1ff; font-weight: 600; text-decoration: none; }
        .bio-link:hover { text-decoration: underline; }
        .tab-bar {
            border-top: 1px solid var(--border);
            display: flex;
            justify-content: center;
            gap: 60px;
            margin-bottom: 24px;
        }
        .tab-item {
            padding: 16px 0;
            color: var(--text-main);
            font-size: 0.8rem;
            font-weight: 600;
            letter-spacing: 1px;
            display: flex;
            align-items: center;
            gap: 6px;
            border-top: 1px solid #fff;
            margin-top: -1px;
        }
        .post-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
        }
        .grid-post {
            position: relative;
            aspect-ratio: 1 / 1;
            background: #18181b;
            border: 1px solid var(--border);
            border-radius: 8px;
            overflow: hidden;
            cursor: pointer;
            transition: opacity 0.2s;
        }
        .grid-post:hover { opacity: 0.85; }
        .grid-post img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .post-num-badge {
            position: absolute;
            top: 12px;
            right: 12px;
            background: rgba(0,0,0,0.75);
            border: 1px solid rgba(255,255,255,0.2);
            color: #fff;
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 0.75rem;
            font-family: 'DM Mono', monospace;
            font-weight: 600;
        }
        /* Modal for post detail */
        .modal {
            display: none;
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0,0,0,0.85);
            z-index: 1000;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .modal-content {
            background: #000;
            border: 1px solid var(--border);
            border-radius: 12px;
            max-width: 900px;
            width: 100%;
            display: flex;
            max-height: 85vh;
            overflow: hidden;
        }
        .modal-img-col {
            flex: 1.2;
            background: #09090b;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .modal-img-col img {
            width: 100%;
            height: 100%;
            object-fit: contain;
        }
        .modal-text-col {
            flex: 1;
            padding: 24px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            border-left: 1px solid var(--border);
        }
        .modal-header {
            display: flex;
            align-items: center;
            gap: 12px;
            padding-bottom: 16px;
            border-bottom: 1px solid var(--border);
        }
        .modal-avatar {
            width: 36px;
            height: 36px;
            border-radius: 50%;
        }
        .modal-body {
            flex: 1;
            padding: 16px 0;
            font-size: 0.95rem;
            line-height: 1.6;
            overflow-y: auto;
        }
        .modal-close {
            position: absolute;
            top: 24px;
            right: 28px;
            color: #fff;
            font-size: 2rem;
            cursor: pointer;
        }
        .post-time {
            font-size: 0.75rem;
            color: var(--text-muted);
            margin-top: 12px;
            text-transform: uppercase;
        }
    </style>
</head>
<body>
    <div class="nav-bar">
        <div class="nav-title">
            <i class="fa-brands fa-instagram" style="color: #ec4899;"></i>
            <span>nexusvibe.ai</span>
            <span class="osint-tag">OSINT ARCHIVE TARGET</span>
        </div>
        <a href="/" style="color: #06b6d4; text-decoration: none; font-size: 0.9rem; font-family: 'Space Grotesk', sans-serif;">
            <i class="fa-solid fa-arrow-left"></i> Return to Developer Portal
        </a>
    </div>

    <div class="container">
        <div class="profile-header">
            <div class="profile-avatar-wrap">
                <img src="/public/images/nexusvibe_avatar.png" alt="NexusVibe" class="profile-avatar">
            </div>
            <div class="profile-info">
                <div class="profile-handle">
                    <span>nexusvibe.ai</span>
                    <i class="fa-solid fa-circle-check badge-verified" title="Verified Tech Account"></i>
                </div>
                <div class="stats-row">
                    <div><span class="stats-num">5</span> posts</div>
                    <div><span class="stats-num">1,420</span> followers</div>
                    <div><span class="stats-num">5</span> following</div>
                </div>
                <div class="bio-block">
                    <div class="bio-title">NexusVibe Technologies</div>
                    <div style="color: var(--text-muted);">Artificial Intelligence & Autonomous Infrastructure</div>
                    <p>Building the future of autonomous intelligence. [Status: OFFLINE]</p>
                    <p>🔗 <a href="/" class="bio-link">https://flagfallctf.duckdns.org:5014</a></p>
                </div>
            </div>
        </div>

        <div class="tab-bar">
            <div class="tab-item"><i class="fa-solid fa-table-cells"></i> POSTS</div>
        </div>

        <div class="post-grid">
            <!-- Post 1 -->
            <div class="grid-post" onclick="openPost(1)">
                <span class="post-num-badge">Post #1</span>
                <img src="/public/images/post1_launch.png" alt="Launch">
            </div>
            <!-- Post 2 -->
            <div class="grid-post" onclick="openPost(2)">
                <span class="post-num-badge">Post #2</span>
                <img src="/public/images/post2_tech.png" alt="Tech">
            </div>
            <!-- Post 3 -->
            <div class="grid-post" onclick="openPost(3)">
                <span class="post-num-badge">Post #3</span>
                <img src="/public/images/post3_funding.png" alt="Funding">
            </div>
            <!-- Post 4 -->
            <div class="grid-post" onclick="openPost(4)">
                <span class="post-num-badge">Post #4</span>
                <img src="/public/images/post4_portal.png" alt="Dev Portal">
            </div>
            <!-- Post 5 (KEY CLUE POST) -->
            <div class="grid-post" onclick="openPost(5)" style="border-color: #ec4899;">
                <span class="post-num-badge" style="background: #ec4899;">Post #5 [CLUE]</span>
                <img src="/public/images/post5_founder_note.png" alt="Origin Archive">
            </div>
        </div>
    </div>

    <!-- Post Detail Modal -->
    <div id="postModal" class="modal" onclick="closeModal(event)">
        <span class="modal-close" onclick="closeModalDirect()">&times;</span>
        <div class="modal-content" onclick="event.stopPropagation()">
            <div class="modal-img-col">
                <img id="mImg" src="" alt="Post">
            </div>
            <div class="modal-text-col">
                <div>
                    <div class="modal-header">
                        <img src="/public/images/nexusvibe_avatar.png" alt="Avatar" class="modal-avatar">
                        <div>
                            <strong style="font-size: 0.95rem;">nexusvibe.ai</strong>
                            <div style="font-size: 0.75rem; color: #a8a8a8;">Original Creator</div>
                        </div>
                    </div>
                    <div id="mBody" class="modal-body"></div>
                </div>
                <div>
                    <div style="display: flex; gap: 16px; font-size: 1.3rem; margin-bottom: 8px;">
                        <i class="fa-regular fa-heart"></i>
                        <i class="fa-regular fa-comment"></i>
                        <i class="fa-regular fa-paper-plane"></i>
                    </div>
                    <div id="mTime" class="post-time"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const POSTS = {
            1: {
                img: '/public/images/post1_launch.png',
                caption: 'Excited to announce the public reveal of NexusVibe! 🚀 We are pioneering autonomous intelligence nodes to redefine low-latency agent orchestration. Big announcements dropping soon! #NexusVibe #AI #TechLaunch #StartupLife',
                time: 'September 12, 2024'
            },
            2: {
                img: '/public/images/post2_tech.png',
                caption: 'Under the hood of the Neural Bridge v1.0. ⚡ 4,000+ commits this quarter and sub-2ms round-trip latency across our multi-region nodes. Engineering excellence at scale. #Infrastructure #SystemsEngineering #Golang #Rust',
                time: 'September 28, 2024'
            },
            3: {
                img: '/public/images/post3_funding.png',
                caption: 'Thrilled to close our $4.2M Seed Round led by Apex Frontiers! 💼 Grateful to our partners who share our belief in decentralized machine cognitive architectures. We are hiring senior infrastructure engineers! #VentureCapital #SeedRound #Startups',
                time: 'October 04, 2024'
            },
            4: {
                img: '/public/images/post4_portal.png',
                caption: 'The internal developer portal is now online for all certified personnel. Remember to route your telemetry through the central gateway. Security first! 🛡️ #DeveloperExperience #CloudNative #DevSecOps',
                time: 'October 18, 2024'
            },
            5: {
                img: '/public/images/post5_founder_note.png',
                caption: 'Throwback to Day 1 when NexusVibe was founded in October 2024! 🎂 What started as a late-night whiteboard session turned into an autonomous intelligence revolution. 💡\\n\\nTo all engineering personnel who submitted access tickets:\\nOur root recovery account is founder@nexusvibe.ai\\nAs declared in our internal standard security policy, emergency maintenance passcodes always follow the strict format: vibe_<founding_year>!\\n\\nKeep your recovery keys safe! 🔐 #NexusVibe #FoundersJourney #October2024 #DevOps #SecurityPolicy',
                time: 'October 24, 2024'
            }
        };

        function openPost(id) {
            const p = POSTS[id];
            document.getElementById('mImg').src = p.img;
            document.getElementById('mBody').innerText = p.caption;
            document.getElementById('mTime').innerText = p.time;
            document.getElementById('postModal').style.display = 'flex';
        }

        function closeModal(e) {
            if (e.target.id === 'postModal') {
                document.getElementById('postModal').style.display = 'none';
            }
        }
        function closeModalDirect() {
            document.getElementById('postModal').style.display = 'none';
        }
    </script>
</body>
</html>`;
    res.send(html);
});

// 5. Logout
app.get('/logout', (req, res) => {
    const cookies = parseCookies(req);
    if (cookies.nexus_session) {
        SESSIONS.delete(cookies.nexus_session);
    }
    res.setHeader('Set-Cookie', 'nexus_session=; Path=/; Expires=Thu, 01 Jan 1970 00:00:00 GMT');
    res.redirect('/');
});

app.listen(PORT, '0.0.0.0', () => {
    console.log(`[+] NexusVibe Developer Portal listening on port ${PORT}`);
});
