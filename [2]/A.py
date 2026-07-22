def main() -> None:
    """ip -> domain"""
    ip: str
    domain: str
    dns: dict[str, str]
    n, m = map(int, input().split())
    dns = {}

    for _ in range(n):
        domain, ip = input().split()
        dns[domain] = ip
    for _ in range(m):
        ip = input()
        domain = dns.get(ip, "PUSTO")
        print(domain)


if __name__ == "__main__":
    main()
