from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# ========================
# HOME PAGE
# ========================
@app.route("/")
def home():
    return render_template("index.html")


# ========================
# SCAN ROUTE
# ========================
@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()

    target = data.get("target")
    scan_type = data.get("type")

    print("Scan Target:", target)
    print("Scan Type:", scan_type)

    # Fake scan data (replace later with real scanning logic)
    results = [
        {"ip": target, "port": 80, "protocol": "TCP", "state": "open"},
        {"ip": target, "port": 443, "protocol": "TCP", "state": "closed"},
        {"ip": target, "port": 22, "protocol": "TCP", "state": "open"},
        {"ip": target, "port": 21, "protocol": "TCP", "state": "closed"}
    ]

    return jsonify(results)


# ========================
# FIREWALL RULES STORAGE
# ========================
firewall_rules = []


# ========================
# ADD RULE ROUTE
# ========================
@app.route("/add_rule", methods=["POST"])
def add_rule():
    data = request.get_json()

    ip = data.get("ip")
    port = data.get("port")
    protocol = data.get("protocol")
    action = data.get("action")

    print("Rule Added:", ip, port, protocol, action)

    rule = {
        "ip": ip,
        "port": port,
        "protocol": protocol,
        "action": action
    }

    firewall_rules.append(rule)

    return jsonify({
        "message": "Rule added successfully",
        "rules": firewall_rules
    })


# ========================
# CHECK TRAFFIC ROUTE
# ========================
@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()

    ip = data.get("ip")
    port = data.get("port")
    protocol = data.get("protocol")

    print("Checking:", ip, port, protocol)

    result = "allowed"

    # simple rule matching logic
    for rule in firewall_rules:
        if (rule["ip"] == ip or rule["ip"] == "any") and \
           (rule["port"] == port or rule["port"] == "any") and \
           (rule["protocol"] == protocol or rule["protocol"] == "any"):

            result = rule["action"]
            break

    return jsonify({"result": result})


# ========================
# RUN APP
# ========================
if __name__ == "__main__":
    app.run(debug=True)