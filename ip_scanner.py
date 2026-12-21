# import ipaddress

# def validate_ip(ip):

#     try:
#         ipaddress.ip_address(ip)
#         print("Valid IP address")

#     except ValueError:
#         print("Invalid IP address")
# validate_ip("192.168.1.1")


def router_info(hostname,ip):
    print(f"hostname: {hostname}")
    print(f"ip address: {ip}")

router_info("R1","192.168.58.10")    