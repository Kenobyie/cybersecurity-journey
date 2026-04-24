ip_list = ["192.168.1.1", "8.8.8.8", "10.0.0.5", "172.16.4.2", "142.250.1.1"]
for ip in ip_list:
    if ip.startswith("10.") or ip.startswith("192.168."):
        print(ip, "→ Private")
    else:
        parts = ip.split(".")
        first = int(parts[0])
        second = int(parts[1])
        if first == 172 and 16 <= second <= 31:
            print(ip, "→ Private")
        else:
            print(ip, "→ Public")
