def decimal_to_binary(ip):
    try:
        octets = ip.split(".")

        if len(octets) != 4:
            return "Error: IP address must contain 4 octets."

        binary_octets = []

        for octet in octets:
            if not octet.isdigit():
                return "Error: Invalid decimal octet."

            number = int(octet)

            if number < 0 or number > 255:
                return "Error: Octets must be between 0 and 255."

            binary_octets.append(format(number, "08b"))

        return ".".join(binary_octets)

    except ValueError:
        return "Error: Invalid IP address."


def binary_to_decimal(ip):
    try:
        octets = ip.split(".")

        if len(octets) != 4:
            return "Error: IP address must contain 4 octets."

        decimal_octets = []

        for octet in octets:
            if len(octet) != 8:
                return "Error: Each binary octet must have 8 bits."

            if not all(bit in "01" for bit in octet):
                return "Error: Binary octets can only contain 0s and 1s."

            decimal_octets.append(str(int(octet, 2)))

        return ".".join(decimal_octets)

    except ValueError:
        return "Error: Invalid binary IP address."


# Main menu
while True:
    print("\n==============================")
    print("       IP ADDRESS CONVERTER")
    print("==============================")
    print("1. Decimal to Binary")
    print("2. Binary to Decimal")
    print("3. Exit")

    choice = input("\nSelect an option (1-3): ")

    if choice == "1":
        ip = input("Enter decimal IP address: ")
        result = decimal_to_binary(ip)

        print("\nDecimal IP: ", ip)
        print("Binary IP:  ", result)

    elif choice == "2":
        ip = input("Enter binary IP address: ")
        result = binary_to_decimal(ip)

        print("\nBinary IP:  ", ip)
        print("Decimal IP: ", result)

    elif choice == "3":
        print("Exiting IP Address Converter.")
        break

    else:
        print("Invalid selection. Please choose 1, 2, or 3.")

