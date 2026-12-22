import os
import time
import random

Y = "\033[1;33m"
R = "\033[1;31m"
G = "\033[1;32m"
C = "\033[1;36m"
W = "\033[1;37m"
Z = "\033[0m"

MESSAGES = [
    "Special offer! Demo message",
    "Your sample notification is ready",
    "IZOO promotional test message",
    "Demo: New service announcement",
    "Welcome to IZOO test system"
]

def header():
    os.system("clear")
    print(Y + r"""
██╗███████╗ ██████╗  ██████╗
██║╚══███╔╝██╔═══██╗██╔═══██╗
██║  ███╔╝ ██║   ██║██║   ██║
██║ ███╔╝  ██║   ██║██║   ██║
██║███████╗╚██████╔╝╚██████╔╝
╚═╝╚══════╝ ╚═════╝  ╚═════╝
""" + Z)

    print(Y + "       SMS-B IZOO")
    print("       CREATED BY : ARYA MOHAMDYAN")
    print("       VERSION 1.2" + Z)
    print(C + "--------------------------------" + Z)
    print(R + " [1] SMS BOMBER" + Z)
    print(R + " [2] CALL BOMBER" + Z)
    print(G + " [0] EXIT" + Z)
    print(C + "--------------------------------" + Z)
    print(G + "       OFFLINE SIMULATOR" + Z)

def sms_demo():
    os.system("clear")
    print(Y + "       IZOO SMS SIMULATOR" + Z)
    print(G + "OFFLINE DEMO - NO SMS SENT" + Z)

    number = input(C + "\nDemo number: " + Z)
    count = input(C + "Number of demo logs: " + Z)

    if not count.isdigit():
        print(R + "Invalid input!" + Z)
        time.sleep(1)
        return

    count = min(int(count), 30)

    for i in range(count):
        msg = random.choice(MESSAGES)
        print(G + f"[DEMO {i+1:02}] {msg}" + Z)
        time.sleep(0.3)

    print(C + "\nDemo completed. No messages were sent." + Z)
    input(W + "\nPress ENTER to return..." + Z)

def main():
    while True:
        header()
        choice = input(C + "\nIZOO > " + Z)

        if choice == "1":
            sms_demo()
        elif choice == "2":
            os.system("clear")
            print(Y + "       SMS-B IZOO" + Z)
            print(Y + "\n       COMING SOON..." + Z)
            input(W + "\nPress ENTER to return..." + Z)
        elif choice == "0":
            print(Y + "GOODBYE FROM IZOO!" + Z)
            break
        else:
            print(R + "Invalid option!" + Z)
            time.sleep(1)

if __name__ == "__main__":
    main()
