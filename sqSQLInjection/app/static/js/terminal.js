// CyberVault: The Broken Archive - Client Interactions

function copyToClipboard(elementId, feedbackId) {
    const textEl = document.getElementById(elementId);
    if (!textEl) return;
    
    const text = textEl.innerText.trim();
    const feedback = document.getElementById(feedbackId);

    function showSuccess() {
        if (feedback) {
            feedback.style.display = 'inline-block';
            feedback.innerText = 'COPIED TO CLIPBOARD!';
            setTimeout(() => {
                feedback.innerText = 'Copy Flag';
            }, 2500);
        }
    }

    function showError() {
        if (feedback) {
            feedback.style.display = 'inline-block';
            feedback.innerText = 'COPY FAILED (Select & Copy manually)';
            setTimeout(() => {
                feedback.innerText = 'Copy Flag';
            }, 3000);
        }
    }

    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(showSuccess).catch(() => {
            // Fallback for non-https or older browser context
            try {
                const textArea = document.createElement("textarea");
                textArea.value = text;
                textArea.style.position = "fixed";
                textArea.style.opacity = "0";
                document.body.appendChild(textArea);
                textArea.select();
                const successful = document.execCommand('copy');
                document.body.removeChild(textArea);
                if (successful) showSuccess();
                else showError();
            } catch (e) {
                showError();
            }
        });
    } else {
        try {
            const textArea = document.createElement("textarea");
            textArea.value = text;
            textArea.style.position = "fixed";
            textArea.style.opacity = "0";
            document.body.appendChild(textArea);
            textArea.select();
            const successful = document.execCommand('copy');
            document.body.removeChild(textArea);
            if (successful) showSuccess();
            else showError();
        } catch (e) {
            showError();
        }
    }
}

function insertPayload(username, password) {
    const userField = document.getElementById('username');
    const passField = document.getElementById('password');
    if (userField && passField) {
        userField.value = username;
        passField.value = password;
        userField.focus();
    }
}

// Interactive Educational Comparison Runner
async function runRepairTest() {
    const testUsername = document.getElementById('test-username').value;
    const testPassword = document.getElementById('test-password').value;
    const outputConsole = document.getElementById('repair-test-output');
    const testBtn = document.getElementById('btn-run-test');

    if (!testUsername) {
        outputConsole.innerHTML = '<span style="color: #ef4444;">[!] Please provide a test username payload.</span>';
        return;
    }

    testBtn.disabled = true;
    testBtn.innerText = 'EXECUTING DUAL TEST...';
    outputConsole.innerHTML = '<span style="color: #00f0ff;">[*] Dispatching payload to vulnerable and parameterized gateways...</span>';

    try {
        const response = await fetch('/api/repair/test', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: testUsername,
                password: testPassword
            })
        });

        const data = await response.json();
        
        let html = '';
        html += '<div style="margin-bottom: 1rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 0.5rem;">';
        html += `<span style="color: #94a3b8;">Input Submitted:</span> <code style="color: #00f0ff;">username="${data.input_tested.username}"</code>, <code style="color: #00f0ff;">password="${data.input_tested.password}"</code>\n`;
        html += '</div>';

        // Vulnerable Result
        html += '<div style="margin-bottom: 1rem; padding: 0.75rem; background: rgba(239, 68, 68, 0.08); border-left: 3px solid #ef4444; border-radius: 4px;">';
        html += '<h4 style="color: #f87171; margin-bottom: 0.35rem;">[1] VULNERABLE RUNTIME (String Interpolation)</h4>';
        html += `<div style="color: #cbd5e1; font-size: 0.85rem;">Status: <strong>${data.vulnerable_gateway.status}</strong></div>`;
        if (data.vulnerable_gateway.executed_query) {
            html += `<div style="margin-top: 0.3rem;"><span style="color: #94a3b8;">Constructed Query:</span> <code style="color: #fca5a5; display: block; margin-top: 2px;">${escapeHtml(data.vulnerable_gateway.executed_query)}</code></div>`;
        }
        if (data.vulnerable_gateway.authenticated) {
            html += `<div style="margin-top: 0.4rem; color: #f87171;">CRITICAL: Authentication bypassed! Logged in as: <strong>${data.vulnerable_gateway.username}</strong> (Clearance Level ${data.vulnerable_gateway.clearance})</div>`;
        }
        html += '</div>';

        // Repaired Result
        html += '<div style="padding: 0.75rem; background: rgba(16, 185, 129, 0.08); border-left: 3px solid #10b981; border-radius: 4px;">';
        html += '<h4 style="color: #34d399; margin-bottom: 0.35rem;">[2] REPAIRED RUNTIME (Parameterized PreparedStatement)</h4>';
        html += `<div style="color: #cbd5e1; font-size: 0.85rem;">Status: <strong>${data.repaired_gateway.status}</strong></div>`;
        if (data.repaired_gateway.query_template) {
            html += `<div style="margin-top: 0.3rem;"><span style="color: #94a3b8;">Template:</span> <code style="color: #6ee7b7; display: block; margin-top: 2px;">${escapeHtml(data.repaired_gateway.query_template)}</code></div>`;
            html += `<div style="margin-top: 0.3rem;"><span style="color: #94a3b8;">Literal Parameters:</span> <code style="color: #a7f3d0;">${JSON.stringify(data.repaired_gateway.bound_parameters)}</code></div>`;
        }
        if (!data.repaired_gateway.authenticated) {
            html += '<div style="margin-top: 0.4rem; color: #10b981;">SECURE: Injection completely neutralized because input was treated as literal data, not executable SQL syntax.</div>';
        }
        html += '</div>';

        outputConsole.innerHTML = html;
    } catch (err) {
        outputConsole.innerHTML = `<span style="color: #ef4444;">[!] Error communicating with testing gateway: ${err.message}</span>`;
    } finally {
        testBtn.disabled = false;
        testBtn.innerText = 'TEST DUAL QUERY EXECUTION';
    }
}

function escapeHtml(text) {
    if (!text) return '';
    return text.replace(/&/g, '&amp;')
               .replace(/</g, '&lt;')
               .replace(/>/g, '&gt;')
               .replace(/"/g, '&quot;')
               .replace(/'/g, '&#039;');
}

// Automated Defensive Security Test Suite Runner
async function runSecurityTestSuite() {
    const outputEl = document.getElementById('security-tests-output');
    const runBtn = document.getElementById('btn-run-suite');
    if (!outputEl) return;

    if (runBtn) {
        runBtn.disabled = true;
        runBtn.innerText = 'EXECUTING SECURITY ASSERTIONS...';
    }

    try {
        const response = await fetch('/api/repair/suite-tests');
        const data = await response.json();

        let html = `
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; padding-bottom: 0.75rem; border-bottom: 1px solid rgba(255,255,255,0.1); flex-wrap: wrap; gap: 0.5rem;">
                <div>
                    <span style="font-size: 0.82rem; color: #94a3b8;">COMPLIANCE AUDIT STATUS:</span>
                    <strong style="color: #10b981; margin-left: 0.5rem;">${data.status} (${data.passed_tests}/${data.total_tests})</strong>
                </div>
                <span class="badge" style="background: rgba(16, 185, 129, 0.2); color: #10b981; border: 1px solid #10b981;">SCORE: ${data.compliance_score}</span>
            </div>
            <div class="table-container" style="margin-bottom: 0;">
                <table class="cyber-table">
                    <thead>
                        <tr>
                            <th>TEST ID</th>
                            <th>ATTACK / VECTOR</th>
                            <th>VULNERABLE RUNTIME</th>
                            <th>REPAIRED RUNTIME</th>
                        </tr>
                    </thead>
                    <tbody>
        `;

        data.tests.forEach(t => {
            const vulnClass = t.vulnerable_engine_status.includes('VULNERABLE') ? 'badge-admin' : 'badge-guest';
            const repClass = t.is_secure ? 'badge-cyan' : 'badge-admin';
            html += `
                <tr>
                    <td style="font-family: var(--font-mono); font-weight: bold; color: var(--accent-cyan);">${escapeHtml(t.id)}</td>
                    <td>
                        <strong style="color: #fff; font-size: 0.88rem;">${escapeHtml(t.name)}</strong>
                        <div style="font-size: 0.78rem; color: var(--text-dim); margin-top: 2px;">${escapeHtml(t.description)}</div>
                        <code style="font-size: 0.75rem; color: #94a3b8; display: inline-block; margin-top: 4px;">${escapeHtml(t.payload)}</code>
                    </td>
                    <td><span class="badge ${vulnClass}" style="font-size: 0.72rem;">${escapeHtml(t.vulnerable_engine_status)}</span></td>
                    <td><span class="badge" style="background: rgba(16, 185, 129, 0.2); color: #6ee7b7; border: 1px solid #10b981; font-size: 0.72rem;">${escapeHtml(t.repaired_engine_status)}</span></td>
                </tr>
            `;
        });

        html += `
                    </tbody>
                </table>
            </div>
        `;

        outputEl.innerHTML = html;
    } catch (err) {
        outputEl.innerHTML = `<span style="color: #ef4444;">[!] Error executing automated tests: ${err.message}</span>`;
    } finally {
        if (runBtn) {
            runBtn.disabled = false;
            runBtn.innerText = 'RE-RUN SECURITY TEST SUITE';
        }
    }
}
