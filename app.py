from flask import Flask, request, jsonify, render_template
import scanner   # ✅ import your scanner.py

app = Flask(__name__)

# ========================
# HOME PAGE
# ========================
@app.route("/")
def home():
    return render_template("index.html")


# ========================
# SCAN ROUTE (REAL NMAP)
# ========================
@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()

    target = data.get("target")
    scan_type = data.get("type")

    print("Scan Target:", target)
    print("Scan Type:", scan_type)

    try:
        # ✅ Call scanner.py to run real Nmap
        results = scanner.scan_target(target, scan_type)
    except Exception as e:
        print("Scan error:", e)
        return jsonify({"error": str(e)}), 500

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

    ip = str(data.get("ip")).lower()
    port = str(data.get("port")).lower()
    protocol = str(data.get("protocol")).lower()
    action = str(data.get("action")).lower()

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

    ip = str(data.get("ip")).lower()
    port = str(data.get("port")).lower()
    protocol = str(data.get("protocol")).lower()

    print("Checking:", ip, port, protocol)

    result = "allow"  # default

    # ✅ Normalize values before comparing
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
