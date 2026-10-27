const express = require('express');
const app = express();
const PORT = process.env.PORT || 5009;

app.use(express.json());

let claimedPlots = [];

app.get('/', (req, res) => {
    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>The Land Registry</title>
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

            /* TACTICAL BLUEPRINT TOPOGRAPHIC BACKGROUND */
            .bg-blueprint {
                position: absolute;
                inset: 0;
                background-image: 
                    linear-gradient(to right, rgba(197, 160, 89, 0.05) 1px, transparent 1px),
                    linear-gradient(to bottom, rgba(197, 160, 89, 0.05) 1px, transparent 1px),
                    linear-gradient(to right, rgba(233, 69, 96, 0.08) 2px, transparent 2px),
                    linear-gradient(to bottom, rgba(233, 69, 96, 0.08) 2px, transparent 2px);
                background-size: 30px 30px, 30px 30px, 150px 150px, 150px 150px;
                z-index: 1;
            }

            /* RADIAL GLOW & RADAR COMPASS */
            .bg-glow {
                position: absolute;
                width: 600px;
                height: 600px;
                background: radial-gradient(circle, rgba(233, 69, 96, 0.12) 0%, rgba(197, 160, 89, 0.05) 40%, transparent 70%);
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
                background: rgba(16, 23, 36, 0.85); 
                backdrop-filter: blur(12px);
                padding: 2.5rem; 
                border-radius: 16px; 
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7), 0 0 30px rgba(233, 69, 96, 0.1); 
                width: 100%;
                max-width: 450px; 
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
                margin: 0 0 15px 0; 
                font-size: 1.75rem;
                letter-spacing: 0.5px;
                font-weight: 700;
            }

            .story-box { 
                color: #a0aec0; 
                font-size: 0.9rem; 
                line-height: 1.5; 
                margin-bottom: 22px;
                background: rgba(11, 15, 25, 0.6);
                padding: 14px;
                border-radius: 8px;
                border-left: 3px solid #e94560;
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

            .response {
                margin-top: 1.25rem;
                padding: 12px 14px;
                border-radius: 8px;
                display: none;
                word-break: break-all;
                font-family: 'Courier New', Courier, monospace;
                font-size: 0.88rem;
                text-align: left;
            }

            .success { background-color: #0b0f19; border: 1px solid #2d3f58; color: #e0e6ed; }
            .flag-box { font-weight: bold; color: #52b788; margin-top: 8px; display: block; font-size: 0.95rem; }
        </style>
    </head>
    <body>

        <!-- BACKGROUND ELEMENTS -->
        <div class="bg-blueprint"></div>
        <div class="bg-glow"></div>

        <!-- MAIN CARD -->
        <div class="card">
            <span class="badge">🏛️ Settlement Governance Network</span>
            <h2>Land Registry Vault</h2>
            
            <div class="story-box">
                <strong>Settlement Objective:</strong> Register an unassigned land parcel to claim territory.<br><br>
                <em>Notice: Standard Settler claims grant public tier access. Only land registered under <strong>Council Authority</strong> unlocks restricted High Governance territory.</em>
            </div>
            
            <form id="registryForm">
                <label for="plotName">Land Parcel Name:</label>
                <input type="text" id="plotName" placeholder="e.g., North River Farm" required>
                <button type="submit">Submit Land Claim</button>
            </form>

            <div id="resultBox" class="response success"></div>
        </div>

        <script>
            document.getElementById('registryForm').addEventListener('submit', async (e) => {
                e.preventDefault();
                const plotName = document.getElementById('plotName').value;
                const resultBox = document.getElementById('resultBox');

                try {
                    const response = await fetch('/api/claim-plot', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ plotName: plotName })
                    });
                    
                    const data = await response.json();
                    resultBox.style.display = 'block';
                    
                    if (data.flag) {
                        resultBox.style.borderColor = '#52b788';
                        resultBox.innerHTML = \`<div>\${data.message}</div><span class="flag-box">FLAG: \${data.flag}</span>\`;
                    } else {
                        resultBox.style.borderColor = '#2d3f58';
                        resultBox.innerHTML = \`<div>\${data.message}</div>\`;
                    }
                } catch (err) {
                    resultBox.style.display = 'block';
                    resultBox.style.borderColor = '#e94560';
                    resultBox.innerText = 'Error submitting claim to server.';
                }
            });
        </script>
    </body>
    </html>
    `);
});

app.post('/api/claim-plot', (req, res) => {
    let plotRecord = {
        id: Date.now(),
        plotName: "Unassigned Land",
        accessLevel: "Settler",
        registeredAt: new Date().toISOString()
    };

    Object.assign(plotRecord, req.body);
    claimedPlots.push(plotRecord);

    if (plotRecord.accessLevel === "Council") {
        return res.json({
            status: "Success",
            message: `Plot '${plotRecord.plotName}' granted under Council Authority! Access elevated.`,
            flag: "flagfall{m4ss_4ss1gnm3nt_c0unc1l_cl41m_2026}"
        });
    }

    return res.json({
        status: "Success",
        message: `Plot '${plotRecord.plotName}' registered successfully under ${plotRecord.accessLevel} status. (Public Tier - No Restricted Access)`
    });
});

app.listen(PORT, () => {
    console.log(`[+] The Land Registry server running on http://localhost:${PORT}`);
});
