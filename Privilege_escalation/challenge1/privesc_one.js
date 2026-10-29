const express = require('express');
const app = express();
const PORT = process.env.PORT || 5012;

app.use(express.json());

// Helper function to decode cookies manually without extra dependencies
function getCookie(req, name) {
    const rawCookies = req.headers.cookie;
    if (!rawCookies) return null;
    const match = rawCookies.split('; ').find(row => row.startsWith(name + '='));
    return match ? match.split('=')[1] : null;
}

// 1. FRONTEND UI & COOKIE INITIALIZATION
app.get('/', (req, res) => {
    let userCookie = getCookie(req, 'session_token');

    // Default payload for new visitors: '{"user":"Settler_104","role":"Citizen"}'
    // Base64 Encoded: eyJ1c2VyIjoiU2V0dGxlcl8xMDQiLCJyb2xlIjoiQ2l0aXplbiJ9
    if (!userCookie) {
        const defaultSession = Buffer.from(JSON.stringify({
            user: "Settler_104",
            role: "Citizen"
        })).toString('base64');

        // res.cookie('session_token', defaultSession, { httpOnly: false });
        res.setHeader('Set-Cookie', `session_token=${defaultSession}; Path=/`);
        userCookie = defaultSession;
    }

    // Decode current session payload for server-side evaluation
    let sessionData = { user: "Unknown", role: "Guest" };
    try {
        const decodedString = Buffer.from(userCookie, 'base64').toString('utf-8');
        sessionData = JSON.parse(decodedString);
    } catch (e) {
        // Handle invalid/malformed base64 strings gracefully
    }

    // const isArchon = sessionData.role === "Archon" || sessionData.role === "Council";

    // Safely convert to string and strip any accidental trailing/leading spaces
    const userRole = (sessionData.role || '').toString().trim();

    const isArchon = userRole === "Archon" || userRole === "Council";
    
    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>High Council Sanctum</title>
        <style>
            * { box-sizing: border-box; }
            body { 
                font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif; 
                background-color: #0b0f19; 
                color: #e0e6ed; 
                min-height: 100vh; 
                margin: 0; 
                display: flex;
                align-items: center;
                justify-content: center;
                position: relative;
                overflow: hidden;
            }

            /* SANCTUM BLUEPRINT GRID & GLOW BACKGROUND */
            .bg-blueprint {
                position: absolute;
                inset: 0;
                background-image: 
                    linear-gradient(to right, rgba(197, 160, 89, 0.04) 1px, transparent 1px),
                    linear-gradient(to bottom, rgba(197, 160, 89, 0.04) 1px, transparent 1px),
                    linear-gradient(to right, rgba(233, 69, 96, 0.06) 2px, transparent 2px),
                    linear-gradient(to bottom, rgba(233, 69, 96, 0.06) 2px, transparent 2px);
                background-size: 25px 25px, 25px 25px, 125px 125px, 125px 125px;
                z-index: 1;
            }

            .bg-glow {
                position: absolute;
                width: 600px;
                height: 600px;
                background: radial-gradient(circle, rgba(233, 69, 96, 0.12) 0%, rgba(197, 160, 89, 0.05) 45%, transparent 70%);
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                z-index: 2;
                pointer-events: none;
            }

            /* MAIN CARD */
            .card { 
                position: relative;
                z-index: 10;
                background: rgba(16, 23, 36, 0.88); 
                backdrop-filter: blur(12px);
                padding: 2.5rem; 
                border-radius: 16px; 
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7), 0 0 30px rgba(233, 69, 96, 0.1); 
                width: 100%;
                max-width: 480px; 
                border: 1px solid rgba(197, 160, 89, 0.3); 
                text-align: center;
            }

            .badge {
                display: inline-block;
                font-size: 0.7rem;
                letter-spacing: 2px;
                text-transform: uppercase;
                color: #c5a059;
                background: rgba(197, 160, 89, 0.1);
                padding: 4px 12px;
                border-radius: 20px;
                border: 1px solid rgba(197, 160, 89, 0.3);
                margin-bottom: 12px;
                font-weight: 700;
            }

            h2 { 
                color: #ffffff; 
                margin: 0 0 12px 0; 
                font-size: 1.75rem;
                letter-spacing: 0.5px;
                font-weight: 700;
            }

            .story-box { 
                color: #a0aec0; 
                font-size: 0.9rem; 
                line-height: 1.55; 
                margin-bottom: 22px;
                background: rgba(11, 15, 25, 0.6);
                padding: 14px;
                border-radius: 8px;
                border-left: 3px solid #c5a059;
                text-align: left;
            }

            .status-box { 
                background: #0b0f19; 
                padding: 14px; 
                border-radius: 8px; 
                margin: 20px 0; 
                font-family: 'Courier New', Courier, monospace; 
                font-size: 0.88rem; 
                border-left: 3px solid #e94560; 
                border: 1px solid #2d3f58;
                border-left-width: 3px;
                border-left-color: #e94560;
                text-align: left; 
                line-height: 1.6;
            }

            .flag-box { 
                background: #102820; 
                color: #52b788; 
                padding: 16px; 
                border-radius: 8px; 
                border: 1px solid #2d6a4f; 
                font-weight: bold; 
                margin-top: 20px; 
                word-break: break-all; 
                font-family: 'Courier New', Courier, monospace;
            }

            .lock-box { 
                background: #2a0e14; 
                color: #f87171; 
                padding: 16px; 
                border-radius: 8px; 
                border: 1px solid #7f1d1d; 
                margin-top: 20px; 
                font-weight: bold; 
                font-size: 0.9rem;
            }

            button { 
                width: 100%;
                padding: 13px;
                margin-top: 1.25rem;
                border: none;
                border-radius: 8px;
                background: linear-gradient(135deg, #e94560 0%, #c73852 100%);
                color: #fff;
                font-weight: 700;
                font-size: 0.95rem;
                cursor: pointer;
                letter-spacing: 0.5px;
                box-shadow: 0 4px 15px rgba(233, 69, 96, 0.3);
                transition: transform 0.15s, box-shadow 0.15s;
            }

            button:hover { 
                transform: translateY(-1px);
                box-shadow: 0 6px 20px rgba(233, 69, 96, 0.4);
            }
        </style>
    </head>
    <body>

        <!-- BACKGROUND ATMOSPHERIC ELEMENTS -->
        <div class="bg-blueprint"></div>
        <div class="bg-glow"></div>

        <!-- MAIN CARD -->
        <div class="card">
            <span class="badge">🏛️ Governance Network</span>
            <h2>High Council Sanctum</h2>
            
            <div class="story-box">
                <strong>Sanctum Objective:</strong> Gain entry to the High Council Directive chambers.<br><br>
                <em>Chamber Security Notice: Access permissions are evaluated directly from your active browser session state ('session_token'). Standard Citizens are turned away—only identities holding verified <strong>Archon</strong> status may access High Directives.</em>
            </div>

            <div class="status-box">
                <strong>Current Active Identity:</strong> ${sessionData.user}<br>
                <strong>Assigned Access Role:</strong> ${sessionData.role}
            </div>

            ${isArchon ? `
                <div class="flag-box">
                    🏛️ ARCHON ACCESS GRANTED<br><br>
                    FLAG: flagfall{b4s3n_c00k13_t4mp3r1ng_p3rv1l3g3_2026}
                </div>
            ` : `
                <div class="lock-box">
                    ⛔ ACCESS DENIED<br>
                    Citizen status detected. Only Archons may view Council Directives.
                </div>
            `}

            <button onclick="location.reload()">Refresh Session State</button>
        </div>
    </body>
    </html>
    `);
});

app.listen(PORT, () => console.log(`[+] Cookie Privilege Escalation running on http://localhost:${PORT}`));
