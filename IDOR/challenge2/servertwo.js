const express = require('express');
const app = express();
const PORT = process.env.PORT || 5010;

app.use(express.json());

// Simulated Database Records
const database = {
    "usr_99812-a3b4-4c5d": {
        role: "Settler",
        username: "Citizen_104",
        record: "Standard agricultural log: Harvest yields are normal across eastern sectors."
    },
    "archon_7710a-f9e8-2d1c": {
        role: "Archon",
        username: "High_Council_Archon",
        record: "CLASSIFIED COUNCIL DIRECTIVE: flagfall{uu1d_l34k_j5_r3c0n_2026}"
    }
};

// 1. PUBLIC LANDING PAGE
app.get('/', (req, res) => {
    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>The Lost Directives</title>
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

            /* ARCHIVE VAULT GRID & GLOW BACKGROUND */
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

            /* MAIN FORM CARD */
            .card { 
                position: relative;
                z-index: 10;
                background: rgba(16, 23, 36, 0.88); 
                backdrop-filter: blur(12px);
                padding: 2.5rem; 
                border-radius: 16px; 
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7), 0 0 30px rgba(233, 69, 96, 0.1); 
                width: 100%;
                max-width: 460px; 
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

            label { 
                display: block; 
                font-weight: 600; 
                font-size: 0.8rem; 
                color: #c5a059;
                text-transform: uppercase;
                letter-spacing: 0.8px;
                text-align: left;
                margin-bottom: 6px;
            }

            input[type="text"] {
                width: 100%;
                padding: 12px 14px;
                border-radius: 8px;
                border: 1px solid #2d3f58;
                background-color: #0b0f19;
                color: #fff;
                font-size: 0.95rem;
                transition: border-color 0.2s, box-shadow 0.2s;
            }

            input[type="text"]:focus {
                outline: none;
                border-color: #e94560;
                box-shadow: 0 0 10px rgba(233, 69, 96, 0.25);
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

            .result {
                margin-top: 1.25rem;
                padding: 14px;
                border-radius: 8px;
                display: none;
                word-break: break-all;
                font-family: 'Courier New', Courier, monospace;
                font-size: 0.88rem;
                text-align: left;
                background-color: #0b0f19;
                border: 1px solid #2d3f58;
                color: #e0e6ed;
            }

            .flag-highlight {
                color: #52b788;
                font-weight: bold;
            }
        </style>
    </head>
    <body>

        <!-- BACKGROUND ATMOSPHERIC ELEMENTS -->
        <div class="bg-blueprint"></div>
        <div class="bg-glow"></div>

        <!-- MAIN CARD -->
        <div class="card">
            <span class="badge">📜 Settlement Records Vault</span>
            <h2>Civilization Archives</h2>
            
            <div class="story-box">
                <strong>Archive Objective:</strong> Query citizen records by supplying a valid Record UUID.<br><br>
                <em>Scribe's Notice: Standard citizen logs are public, but Archon directives are protected by randomized UUID keys. A recent scribe update left client debugging scripts exposed in the site source—inspect the application assets to locate the Archon's hidden UUID.</em>
            </div>

            <form id="archiveForm">
                <label for="uuidInput">Session Record UUID:</label>
                <input type="text" id="uuidInput" value="usr_99812-a3b4-4c5d" required>
                <button type="submit">Search Archives</button>
            </form>

            <div id="resultBox" class="result"></div>
        </div>

        <!-- LEAK LOCATION: Frontend script file -->
        <script src="/js/app.js"></script>
    </body>
    </html>
    `);
});

// 2. THE LEAKED FRONTEND JS FILE
app.get('/js/app.js', (req, res) => {
    res.type('application/javascript');
    res.send(`
// Civilization Archive Helper Functions v1.0.4
console.log("[+] Archive helper script initialized.");

// TODO: Remove before production deploy!
// DEBUG: Archon test UUID: "archon_7710a-f9e8-2d1c"

document.getElementById('archiveForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const uuid = document.getElementById('uuidInput').value;
    const resultBox = document.getElementById('resultBox');

    try {
        const res = await fetch('/api/archive?uuid=' + encodeURIComponent(uuid));
        const data = await res.json();
        
        resultBox.style.display = 'block';
        if (data.error) {
            resultBox.style.borderColor = '#e94560';
            resultBox.innerHTML = '<span style="color: #e94560;">' + data.error + '</span>';
        } else {
            const isArchon = data.role === "Archon";
            resultBox.style.borderColor = isArchon ? '#52b788' : '#2d3f58';
            
            resultBox.innerHTML = '<strong>User:</strong> ' + data.username + '<br>' +
                                  '<strong>Role:</strong> ' + data.role + '<br><br>' +
                                  '<strong>Record:</strong> ' + (isArchon ? '<span class="flag-highlight">' + data.record + '</span>' : data.record);
        }
    } catch(err) {
        resultBox.style.display = 'block';
        resultBox.style.borderColor = '#e94560';
        resultBox.innerText = 'Failed to fetch record from vault.';
    }
});
    `);
});

// 3. UNPROTECTED BACKEND API (Vulnerable to IDOR)
app.get('/api/archive', (req, res) => {
    const requestedUuid = req.query.uuid;
    const record = database[requestedUuid];

    if (record) {
        return res.json(record);
    }

    return res.status(404).json({ error: "No record found for the provided UUID." });
});

app.listen(PORT, () => console.log(`[+] UUID IDOR challenge running on http://localhost:${PORT}`));
