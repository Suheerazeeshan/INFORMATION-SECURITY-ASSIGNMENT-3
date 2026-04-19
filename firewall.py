rules = []

def add_rule(ip, port, protocol, action):
    rules.append({
        "ip": ip,
        "port": port,
        "protocol": protocol,
        "action": action
    })

def check_packet(ip, port, protocol):
    for rule in rules:
        if (rule["ip"] == ip or rule["ip"] == "any") and \
           (str(rule["port"]) == str(port) or rule["port"] == "any") and \
           (rule["protocol"] == protocol or rule["protocol"] == "any"):
            return rule["action"]
    return "allow"