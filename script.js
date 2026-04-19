let chart = null; // global chart variable

// ========================
// START SCAN FUNCTION
// ========================
function startScan() {
    console.log("Scan button clicked");

    let target = document.getElementById("target").value;
    let type = document.getElementById("scanType").value;

    // Input check
    if (!target) {
        alert("Please enter a target IP");
        return;
    }

    fetch("/scan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ target: target, type: type })
    })
    .then(res => res.json())
    .then(data => {
        console.log("Scan result:", data);

        let table = document.getElementById("results");

        // Reset table
        table.innerHTML = `
        <tr>
            <th>IP</th>
            <th>Port</th>
            <th>Protocol</th>
            <th>Status</th>
        </tr>`;

        if (!data || data.length === 0) {
            alert("No scan results received");
            return;
        }

        let openPorts = 0;
        let closedPorts = 0;

        // Fill table
        data.forEach(row => {
            table.innerHTML += `
            <tr>
                <td>${row.ip}</td>
                <td>${row.port}</td>
                <td>${row.protocol}</td>
                <td>${row.state}</td>
            </tr>`;

            if (row.state === "open") openPorts++;
            else closedPorts++;
        });

        // Draw chart after short delay (fix rendering issue)
        setTimeout(() => {
            drawChart(openPorts, closedPorts);
        }, 50);
    })
    .catch(err => {
        console.error("Scan error:", err);
        alert("Scan failed. Check backend /scan route.");
    });
}

// ========================
// DRAW CHART FUNCTION
// ========================
function drawChart(openPorts, closedPorts) {
    const canvas = document.getElementById("chart");

    if (!canvas) {
        console.error("Chart canvas not found");
        return;
    }

    const ctx = canvas.getContext("2d");

    // destroy previous chart
    if (chart) {
        chart.destroy();
        chart = null;
    }

    // clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    chart = new Chart(ctx, {
        type: "pie",
        data: {
            labels: ["Open Ports", "Closed Ports"],
            datasets: [{
                data: [openPorts, closedPorts],
                backgroundColor: ["#22c55e", "#ef4444"],
                borderColor: "#ffffff",
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: {
                duration: 800
            },
            plugins: {
                legend: {
                    position: "bottom",
                    labels: {
                        color: "white"
                    }
                }
            }
        }
    });

    console.log("Chart rendered:", openPorts, closedPorts);
}

// ========================
// ADD FIREWALL RULE
// ========================
function addRule() {
    let ip = document.getElementById("ip").value;
    let port = document.getElementById("port").value;
    let protocol = document.getElementById("protocol").value;
    let action = document.getElementById("action").value;

    fetch("/add_rule", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ip, port, protocol, action })
    })
    .then(res => res.json())
    .then(data => {
        alert("Rule Added Successfully");
    })
    .catch(err => {
        console.error("Rule error:", err);
    });
}

// ========================
// CHECK TRAFFIC
// ========================
function checkTraffic() {
    let ip = document.getElementById("ip").value;
    let port = document.getElementById("port").value;
    let protocol = document.getElementById("protocol").value;

    fetch("/check", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ip, port, protocol })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerText =
            "Result: " + data.result;
    })
    .catch(err => {
        console.error("Traffic check error:", err);
    });
}