def ip_to_binary(ip_address):
    try:
        # Split the IP address into four octets
        octets = ip_address.split(".")

        # Validate that there are exactly four octets
        if len(octets) != 4:
            return "Error: An IPv4 address must contain four octets."

        binary_octets = []

        for octet in octets:
            number = int(octet)

            # Validate the octet range
            if number < 0 or number > 255:
                return "Error: Each octet must be between 0 and 255."

            # Convert to 8-bit binary
            binary_octets.append(format(number, "08b"))

        return ".".join(binary_octets)

    except ValueError:
        return "Error: Invalid IP address."


# Get input from the user
ip = input("Enter an IPv4 address: ")

# Convert and display the result
binary_ip = ip_to_binary(ip)

print("Decimal IP: ", ip)
print("Binary IP:  ", binary_ip)

