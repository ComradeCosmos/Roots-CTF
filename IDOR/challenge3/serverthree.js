const express = require('express');
const app = express();
const PORT = process.env.PORT || 5011;

app.use(express.json());

// Simulated File Storage
const archiveFiles = {
    "public_blueprint.txt": `=== CIVILIZATION ARCHIVES: SETTLEMENT ERA ===
Status: Public Record
Title: Settlement Water Mill Schematic
Author: Archon Scribe

SECURITY NOTICE:
All public files are logged under standard naming conventions.

FLAG: flagfall{n3v3r_g0nn4_g1v3_y0u_up_2026}`,

    "classified_blueprint.txt": `=== CIVILIZATION ARCHIVES: SETTLEMENT ERA ===
Status: TOP SECRET / ARCHON EYES ONLY
Title: Real Settlement Defense Plan

FLAG: flagfall{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}`
};

// 1. FRONTEND UI & PRANK MODAL
app.get('/', (req, res) => {
    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>The Blueprint Vault</title>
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

            /* VAULT BLUEPRINT GRID & GLOW BACKGROUND */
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

            .btn { 
                display: inline-block; 
                width: 100%; 
                padding: 13px; 
                margin-top: 10px; 
                background: linear-gradient(135deg, #e94560 0%, #c73852 100%);
                color: #fff; 
                text-decoration: none; 
                border-radius: 8px; 
                font-weight: 700; 
                font-size: 0.95rem;
                box-shadow: 0 4px 15px rgba(233, 69, 96, 0.3);
                transition: transform 0.15s, box-shadow 0.15s;
            }

            .btn:hover {
                transform: translateY(-1px);
                box-shadow: 0 6px 20px rgba(233, 69, 96, 0.4);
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
                background: #0b0f19; 
                color: #fff; 
                font-size: 0.95rem;
                text-align: center;
                transition: border-color 0.2s, box-shadow 0.2s;
            }

            input[type="text"]:focus {
                outline: none;
                border-color: #e94560;
                box-shadow: 0 0 10px rgba(233, 69, 96, 0.25);
            }

            .submit-btn { 
                width: 100%; 
                padding: 13px; 
                margin-top: 12px; 
                background: #0F9D58; 
                color: #fff; 
                border: none; 
                border-radius: 8px; 
                cursor: pointer; 
                font-weight: 700; 
                font-size: 0.95rem;
                box-shadow: 0 4px 12px rgba(15, 157, 88, 0.3);
                transition: background 0.2s;
            }

            .submit-btn:hover {
                background: #0d8a4e;
            }
            
            /* PRANK POPUP MODAL STYLES */
            #prankModal { 
                display: none; 
                position: fixed; 
                top: 0; 
                left: 0; 
                width: 100%; 
                height: 100%; 
                background: rgba(0,0,0,0.85); 
                justify-content: center; 
                align-items: center; 
                z-index: 1000; 
                backdrop-filter: blur(6px);
            }

            .modal-content { 
                background: #16213e; 
                padding: 1.5rem; 
                border-radius: 16px; 
                width: 440px; 
                text-align: center; 
                border: 2px solid #e94560; 
                box-shadow: 0 10px 40px rgba(233, 69, 96, 0.3);
            }

            /* POLISHED MEME CARD */
            .meme-container {
                position: relative;
                background: #0b0f19;
                border-radius: 10px;
                overflow: hidden;
                border: 1px solid rgba(197, 160, 89, 0.4);
                margin: 15px 0 12px 0;
            }

            .meme-caption {
                background: #182232;
                color: #e0e6ed;
                font-weight: 600;
                font-size: 0.88rem;
                padding: 10px 14px;
                line-height: 1.4;
                border-bottom: 1px solid #2d3f58;
                text-align: center;
            }

            .meme-gif {
                width: 100%;
                max-height: 260px;
                object-fit: contain;
                display: block;
                background: #000;
            }

            .hint-box { 
                background: #0b0f19; 
                padding: 12px; 
                border-radius: 8px; 
                color: #e94560; 
                font-weight: 600; 
                margin-top: 12px; 
                font-size: 0.85rem; 
                text-align: left;
                border: 1px solid #2d3f58;
                border-left: 3px solid #e94560;
                line-height: 1.5;
            }

            .close-btn { 
                background: #2d3f58; 
                color: #fff; 
                border: none; 
                padding: 10px 18px; 
                border-radius: 6px; 
                margin-top: 14px; 
                cursor: pointer; 
                font-weight: 600;
                transition: background 0.2s;
            }

            .close-btn:hover {
                background: #3e5678;
            }
        </style>
    </head>
    <body>

        <!-- BACKGROUND ATMOSPHERIC ELEMENTS -->
        <div class="bg-blueprint"></div>
        <div class="bg-glow"></div>

        <!-- MAIN CARD -->
        <div class="card">
            <span class="badge">📂 Blueprint Vault</span>
            <h2>Blueprint Vault</h2>
            
            <div class="story-box">
                <strong>Vault Objective:</strong> Download official schematics and verify the extracted flag below.<br><br>
                <em>Scribe's Notice: Public water mill schematics are available to all settlers. However, classified defense blueprints are restricted under confidential naming prefixes.</em>
            </div>
            
            <a href="/download?file=public_blueprint.txt" class="btn">📥 Download Public Blueprint (.txt)</a>

            <div style="margin-top: 25px; border-top: 1px solid #2d3f58; padding-top: 18px;">
                <label for="flagInput">Submit Found Flag:</label>
                <input type="text" id="flagInput" placeholder="CTF{...}">
                <button onclick="verifyFlag()" class="submit-btn">Verify Flag</button>
            </div>
        </div>

        <!-- PRANK POPUP MODAL (Custom Meme) -->
        <div id="prankModal">
            <div class="modal-content">
                <h2 style="color: #e94560; margin: 0 0 5px 0;">NICE TRY! 🗿</h2>
                
                <div class="meme-container">
                    <div class="meme-caption">
                        Aadha sawaal padhke jawaab dene ki aadat <br> yahan bhi le aaye 😭?
                    </div>
                    
                    <img 
                        src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOWVzYzFqMzlxZnByMjFpMW9rMnExNm1veTE5a241NzhxaWUwdDgwNCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/ZpH1QotzqBebrTRRlZ/giphy.gif" 
                        alt="Ravi Kishan Cafe Meme" 
                        class="meme-gif"
                    />
                </div>
                
                <div class="hint-box">
                    💡 <strong>HINT:</strong> You just submitted the decoy flag! Check your browser's download link parameter carefully. Public files use <code>public_</code>, but confidential Archon blueprints start with <code>classified_</code>.
                </div>
                
                <button onclick="closeModal()" class="close-btn">Close & Try Again</button>
            </div>
        </div>

        <script>
            function verifyFlag() {
                const flag = document.getElementById('flagInput').value.trim();
                
                if (flag === "flagfall{n3v3r_g0nn4_g1v3_y0u_up_2026}") {
                    // Trigger the meme modal popup!
                    document.getElementById('prankModal').style.display = 'flex';
                } else if (flag === "flagfall{d1r3ct0ry_tr4v3rs4l_f1l3_l34k_2026}") {
                    alert("🎉 CONGRATULATIONS! You solved the challenge!");
                } else {
                    alert("❌ Incorrect flag. Try again!");
                }
            }

            function closeModal() {
                document.getElementById('prankModal').style.display = 'none';
            }
        </script>
    </body>
    </html>
    `);
});

// 2. FILE DOWNLOAD ROUTE (Vulnerable Parameter)
app.get('/download', (req, res) => {
    const filename = req.query.file;

    if (archiveFiles[filename]) {
        res.setHeader('Content-Type', 'text/plain');
        res.setHeader('Content-Disposition', `attachment; filename="${filename}"`);
        return res.send(archiveFiles[filename]);
    }

    return res.status(404).send("Error 404: File not found in Civilization Vault.");
});

app.listen(PORT, () => console.log(`[+] File Download Prank challenge running on http://localhost:${PORT}`));
