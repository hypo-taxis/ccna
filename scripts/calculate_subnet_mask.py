def calculate_subnet_mask(ip_address, prefix):
    try:
        # Validate IP address
        octets = ip_address.split(".")

        if len(octets) != 4:
            return "Error: Invalid IP address."

        for octet in octets:
            if not octet.isdigit() or not 0 <= int(octet) <= 255:
                return "Error: Invalid IP address."

        # Validate CIDR prefix
        if not 0 <= prefix <= 32:
            return "Error: Prefix must be between 0 and 32."

        # Create 32-bit subnet mask
        mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF

        # Convert mask into four decimal octets
        subnet_octets = [
            str((mask >> (24 - 8 * i)) & 255)
            for i in range(4)
        ]

        return ".".join(subnet_octets)

    except ValueError:
        return "Error: Invalid input."


# Get user input
ip = input("Enter IP address: ")
prefix = int(input("Enter CIDR prefix (e.g. 24): "))

# Calculate subnet mask
subnet_mask = calculate_subnet_mask(ip, prefix)

print("IP Address:  ", ip)
print("Subnet Mask: ", subnet_mask)

