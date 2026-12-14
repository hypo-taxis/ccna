import ipaddress

def subnet_calculator():
    print("===================================")
    print("      MULTIPLE SUBNET CALCULATOR")
    print("===================================")
    print("Enter 'done' when you have finished.\n")

    subnet_number = 1

    while True:
        ip = input("Enter network address (or done): ")

        if ip.lower() == "done":
            break

        cidr = input("Enter CIDR prefix: ")

        try:
            # Create network
            network = ipaddress.ip_network(
                f"{ip}/{cidr}",
                strict=False
            )

            # Calculate network information
            network_addr = network.network_address
            broadcast_addr = network.broadcast_address
            subnet_mask = network.netmask
            total_addresses = network.num_addresses

            # Calculate usable host range
            if network.prefixlen <= 30:
                first_host = network_addr + 1
                last_host = broadcast_addr - 1
                usable_hosts = total_addresses - 2

            elif network.prefixlen == 31:
                first_host = network_addr
                last_host = broadcast_addr
                usable_hosts = 2

            else:
                first_host = network_addr
                last_host = network_addr
                usable_hosts = 1

            # Display results
            print("\n-----------------------------------")
            print(f"SUBNET {subnet_number}")
            print("-----------------------------------")

            print("Network Address:      ", network_addr)
            print("CIDR Prefix:          ", f"/{network.prefixlen}")
            print("Subnet Mask:          ", subnet_mask)
            print("First Usable Host:    ", first_host)
            print("Last Usable Host:     ", last_host)
            print("Broadcast Address:    ", broadcast_addr)
            print("Total IP Addresses:   ", total_addresses)
            print("Usable Host Addresses:", usable_hosts)

            subnet_number += 1

        except ValueError as error:
            print("Invalid input:", error)
            print("Please try again.\n")

    print("\n===================================")
    print("Subnet calculations completed.")
    print("Total subnets calculated:", subnet_number - 1)
    print("===================================")


# Run program
subnet_calculator()

