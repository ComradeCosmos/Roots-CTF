const express = require('express');
const app = express();
const PORT = process.env.PORT || 5013;

app.use(express.json());

// Helper functions for base64url encoding/decoding (compatible across all Node versions)
function base64urlDecode(str) {
    if (!str) return '';
    let base64 = str.replace(/-/g, '+').replace(/_/g, '/');
    while (base64.length % 4) {
        base64 += '=';
    }
    return Buffer.from(base64, 'base64').toString('utf-8');
}

function base64urlEncode(str) {
    return Buffer.from(str, 'utf-8').toString('base64')
        .replace(/=/g, '')
        .replace(/\+/g, '-')
        .replace(/\//g, '_');
}

// Helper function to extract cookie from request
function getCookie(req, name) {
    const rawCookies = req.headers.cookie;
    if (!rawCookies) return null;
    const match = rawCookies.split('; ').find(row => row.startsWith(name + '='));
    return match ? match.split('=')[1] : null;
}

// 1. FRONTEND UI & VULNERABLE JWT EVALUATION
app.get('/', (req, res) => {
    let jwtToken = getCookie(req, 'jwt_session');

    // Default Token for new visitors (Header: {"alg":"HS256","typ":"JWT"}, Payload: {"user":"Settler_104","role":"Citizen"})
    if (!jwtToken) {
        const defaultHeader = base64urlEncode(JSON.stringify({ alg: "HS256", typ: "JWT" }));
        const defaultPayload = base64urlEncode(JSON.stringify({ user: "Settler_104", role: "Citizen" }));
        const dummySignature = "signature_hash_placeholder";

        jwtToken = `${defaultHeader}.${defaultPayload}.${dummySignature}`;
        res.setHeader('Set-Cookie', `jwt_session=${jwtToken}; Path=/`);
    }

    // VULNERABLE JWT VERIFICATION ROUTINE
    let sessionData = { user: "Unknown", role: "Guest" };
    try {
        const parts = jwtToken.split('.');
        if (parts.length >= 2) {
            const header = JSON.parse(base64urlDecode(parts[0]));
            const payload = JSON.parse(base64urlDecode(parts[1]));

            // VULNERABILITY: Blindly trusting the header's "alg" property!
            if (header.alg && header.alg.toLowerCase() === 'none') {
                // Accepts token with NO signature verification!
                sessionData = payload;
            } else if (header.alg === 'HS256') {
                // Standard verification path: HS256 tokens are signed by the Council server.
                // Modifying role to Archon under HS256 fails signature verification.
                if (payload.role && (payload.role === 'Archon' || payload.role === 'Admin')) {
                    sessionData = { user: payload.user || "Unknown", role: "Unverified_Citizen (Invalid HS256 Signature)" };
                } else {
                    sessionData = payload;
                }
            }
        }
    } catch (e) {
        // Handle malformed tokens gracefully
    }

    const isArchon = sessionData.role === "Archon" || sessionData.role === "Admin";

    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Vault Authorization Node</title>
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

            /* BLUEPRINT GRID BACKGROUND */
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

            /* MAIN CARD CONTAINER */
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
                font-size: 0.88rem; 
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
            <h2>Vault Authorization Node</h2>

            <div class="story-box">
                <strong>Settlement Objective:</strong> Bypass identity checks to extract classified Council Directives.<br><br>
                <em>Authorization Notice: Node security validates session claims via a three-part JSON Web Token stored in your browser ('jwt_session'). Unsigned claims are typically rejected, but rumor has it the vault gateway blindly follows token header instructions...</em>
            </div>

            <div class="status-box">
                <strong>Active Identity:</strong> ${sessionData.user}<br>
                <strong>Session Role:</strong> ${sessionData.role}
            </div>

            ${isArchon ? `
                <div class="flag-box">
                    🔓 ARCHON CLEARANCE VERIFIED<br><br>
                    FLAG: flagfall{jwt_n0n3_4lg0r1thm_fl4w_2026}
                </div>
            ` : `
                <div class="lock-box">
                    ⛔ ACCESS DENIED<br>
                    Role 'Citizen' is unprivileged. High Council Archon status required.
                </div>
            `}

            <button onclick="location.reload()">Re-evaluate JWT Token</button>
        </div>
    </body>
    </html>
    `);
});

app.listen(PORT, () => console.log(`[+] JWT Challenge running on http://localhost:${PORT}`));
