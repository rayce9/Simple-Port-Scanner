
'''
Rayce Pickens
Port Scanner 
12/24/2026

'''
import socket 

import ipaddress



def make_Connection(address):

    try:
        socket.create_connection(address, .5)
        print(f"Service found at {address}")
    
    
    except:
        print("Could not make connection")
    




while True:

    ip_addr = input("enter a target IP")


    try:
        ipaddress.ip_address(ip_addr)
        break

    except ValueError:
        print("Enter a valid ip\n")


    
while True:

    lower_range = input("Enter port you want scan to start at: ")
    upper_range = input("Enter port to stop at: ")

    # Check for empty inputs
    if not lower_range or not upper_range:
        print("You must enter a port number!")
        continue

    # Check if inputs are numbers
    if not lower_range.isdigit() or not upper_range.isdigit():
        print("Ports must be numbers!")
        continue

    # Convert to integers
    lower_range = int(lower_range)
    upper_range = int(upper_range)

    # Check valid port range
    if lower_range < 1 or upper_range < 1:
        print("Port numbers cannot be 0!")
        continue

    if lower_range > 65535 or upper_range > 65535:
        print("Port numbers cannot exceed 65535!")
        continue

    # Check starting port is smaller than ending port
    if lower_range > upper_range:
        print("Starting port cannot be greater than ending port!")
        continue

    break

    



for i in range(lower_range, upper_range + 1):
    
    addy = (ip_addr,i) 
    make_Connection(addy)