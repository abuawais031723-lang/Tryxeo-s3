async function triggerMarketScan() {
    const inputField = document.getElementById("nicheInput");
    const display = document.getElementById("outputDisplay");
    const btn = document.getElementById("scanBtn");
    const targetNiche = inputField.value.trim();

    if (!targetNiche) {
        display.innerHTML = `<span style="color: #ef4444;">// System Exception: Please specify a valid target market.</span>`;
        return;
    }

    btn.disabled = true;
    btn.innerText = "Analyzing Index Layers...";
    display.innerHTML = `<div class="loading-spinner">> Infiltrating surface data layers... Crawling active forums [2026]... Extracting transactional intent vectors... Please wait.</div>`;

    try {
        const response = await fetch('/api/scan', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ niche: targetNiche })
        });

        const data = await response.json();

        if (data.success) {
            // Replace line breaks for clean terminal HTML reading
            let systemOutput = data.payload.replace(/\n/g, "<br>");
            display.innerHTML = `<div style="color: #34d399;">${systemOutput}</div>`;
        } else {
            display.innerHTML = `<span style="color: #ef4444;">// Engine Error: ${data.error}</span>`;
        }
    } catch (err) {
        display.innerHTML = `<span style="color: #ef4444;">// Connection Interrupted: Failed to link to serverless runtime.</span>`;
    } finally {
        btn.disabled = false;
        btn.innerText = "Scan Market";
    }
}

function clearTerminal() {
    document.getElementById("outputDisplay").innerHTML = `<div class="placeholder-text">// System idling... Input target market parameters and initiate scan sequence.</div>`;
    document.getElementById("nicheInput").value = "";
}