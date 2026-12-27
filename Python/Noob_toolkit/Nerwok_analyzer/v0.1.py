import socket


def get_ips():
    adresses = set()
    user_domain = input("Enter domain: ").strip()

    try:
        result = socket.getaddrinfo(user_domain, 443)
        for i in result:
            ip_host = i[4]
            ip = ip_host[0]
            addresses.add(ip)

            return addresses

    except socket.gaierror:
        print("oops.. cant get ip")
        return 0


def main():
    addresses = get_ips()
    print(addresses)

if __name__ == "__main__":
    main()