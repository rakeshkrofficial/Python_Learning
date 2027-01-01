
# Decimal to binary,octal,hexadecimal

print(bin(10))
print(oct(10))
print(hex(10))

# binary to other

b_num = "1101"

dec = int(b_num,2)

print("Binary :",b_num)
print("decimal :", dec)
print("octal :", oct(dec))
print("HexaDecimal :", hex(dec))

# first convert non-decimal number system  to decimal then convert any other number system using bin(),oct(),hex() function