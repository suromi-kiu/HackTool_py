#!/usr/bin/env python3

from modules import port_scanner, HashCrack, SubnettingTool
from termcolor import colored

import os, sys, argparse, subprocess

def arguments():

    argu = argparse.ArgumentParser(description='Recolection of Tools')
    argu.add_argument('-v', '--version', action='version', version='%(prog)s 1.1', help="Version")
    argu.add_argument('-m', '--mode', dest="mode", choices=["PortScanner", "HashCrack", "SubnettingTool"], required=True, help='Write the mode [PortScanner -t -p]')
    argu.add_argument('-hm', '--hashcrack_mode', dest="hash_mode", choices=["MD5","SHA1","LM"], help='Write the Mode of HashCrack')
    argu.add_argument('-t', '--target', dest="target", required=True, help="[PortScanner :: Write the IP] [HashCrack :: Write the password's file] [SubnettingTool :: Write the HOST]")
    argu.add_argument('-p', '--payload', dest="payload", help='[PortScanner :: -p [22][22-100][22,23]] [HashCrack :: -p Wordlist.txt] [SubnettingTool :: -p 24 [Write the CIDR]]')

    return argu

def modes(data):

    parsed_data = data.parse_args()
    match parsed_data.mode:
        case "PortScanner":
            if not parsed_data.payload:
                print(colored("\n[!] Write Ports [22][22-100][22,23,24,25]","red"))
                print(colored("\n\t[+] Use (PortScanner): -m PortScanner -t 10.10.10.10 -p 10-100","yellow"))
                data.print_help()
            else:
                print(colored(f"\n{80*'-'}\n","blue"))
                subprocess.run(['figlet "Port Scanner" | lolcat -f | boxes -d stone'], shell=True)
                scanner = port_scanner.PortScanner(parsed_data.target, parsed_data.payload)
                scanner.port_scanner()
        case "HashCrack":
            if not parsed_data.hash_mode or not parsed_data.payload:
                print(colored("\n[!] Write the mode (MD5 or LM or SHA1) or write the payload (The Wordlist's file to crack Passwords)","red"))
            else:
                subprocess.run(['figlet "HashCrack" | lolcat -f | boxes -d stone'], shell=True)
                print(colored(f"\n{35*'-'}Provied Data{35*'-'}","green"))
                print(colored(f"\n\t[+] Mode: {parsed_data.hash_mode}","blue"))
                print(colored(f"\t[+] Password's file: {parsed_data.target}","blue"))
                print(colored(f"\t[+] Wordlist's file: {parsed_data.payload}","blue"))
                hashcrack = HashCrack.Hash_Crack(parsed_data.hash_mode, parsed_data.target, parsed_data.payload)
                hashcrack.cracking_hashes()
        case "SubnettingTool":
            if not parsed_data.payload:
                print(colored("\n[!] Write the CIDR of your IPV4 HOST","red"))
            else:
                subprocess.run(['figlet "Subnetting Tool" | lolcat -f | boxes -d stone'], shell=True)
                print(colored(f"\n{35*'-'}Provied Data{35*'-'}","green"))
                subnet = SubnettingTool.subnetting_tool(parsed_data.target, parsed_data.payload)
                subnet.make_request()
        case _:
            print(parsed_data.mode)

def main():

    command = 'figlet "hacktool.py" | lolcat -f | boxes -d twisted'
    subprocess.run(command, shell=True)
    print("\n")

    argument = arguments()
    modes(argument)

if __name__ == "__main__":

    main()
