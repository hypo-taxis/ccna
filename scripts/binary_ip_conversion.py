def binary_to_ip(binary_address):
    try:
        # Split the binary address into four octets
        octets = binary_address.split(".")

        # Validate that there are exactly four octets
        if len(octets) != 4:
            return "Error: An IPv4 address must contain four octets."

        decimal_octets = []

        for octet in octets:
            # Check that each octet contains exactly 8 bits
            if len(octet) != 8:
                return "Error: Each octet must contain exactly 8 bits."

            # Check that each character is binary (0 or 1)
            if not all(bit in "01" for bit in octet):
                return "Error: Binary octets can only contain 0s and 1s."

            # Convert binary to decimal
            decimal_octets.append(str(int(octet, 2)))

        return ".".join(decimal_octets)

    except ValueError:
        return "Error: Invalid binary IP address."


# Get input from the user
binary_ip = input("Enter a binary IPv4 address: ")

# Convert and display the result
decimal_ip = binary_to_ip(binary_ip)

print("Binary IP:  ", binary_ip)
print("Decimal IP: ", decimal_ip)

