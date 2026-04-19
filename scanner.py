import nmap

def scan_target(target, scan_type):
    nm = nmap.PortScanner()

    if scan_type == "TCP":
        nm.scan(target, arguments="-sS")
    elif scan_type == "UDP":
        nm.scan(target, arguments="-sU")
    else:
        nm.scan(target, arguments="-sT")

    results = []

    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            for port in nm[host][proto].keys():
                results.append({
                    "ip": host,
                    "port": port,
                    "protocol": proto,
                    "state": nm[host][proto][port]["state"]
                })

    return results