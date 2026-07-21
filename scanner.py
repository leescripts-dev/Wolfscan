import nmap


def scanner_target(ip, ports="1-1000"):
    nm = nmap.PortScanner()

    nm.scan(
        ip,
        ports=ports,
        arguments="-sV"
    )

    return nm