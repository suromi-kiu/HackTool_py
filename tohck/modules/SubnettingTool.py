#!/usr/bin/env python3

from termcolor import colored
import re, sys

class subnetting_tool:

    def __init__(self, target, cidr):
        self.target = target
        self.cidr = cidr
        self.pattern = re.compile(r'(([0-9]{1,3}\.){3}[0-9]{1,3})')
    
    def get_total_hosts(self):
        if(int(self.cidr) <=32 or int(self.cidr) >=0):
            return (2 ** (32 - int(self.cidr))) -2  
        else:
            print(colored("[!] CIDR IS NO CORRECT, range from 0 to 32", 'red'))
            sys.exit(1)

    def format_ip(self, ip):

        return format(int(ip), '08b')

    def convert_ip_to_binary(self):
        if self.pattern.search(self.target):
            octets = self.target.split(".")
            return f"{self.format_ip(octets[0])}.{self.format_ip(octets[1])}.{self.format_ip(octets[2])}.{self.format_ip(octets[3])}"
        else:
            print(colored("\n\t[!] The format of the IP is not correct", 'red'))
            sys.exit(1)

    def calculate_netmask(self, binary_ip):
        octets = binary_ip.split(".")
        net_mask_binary = ['00000000', '00000000', '00000000', '00000000']
        tag = 0
        muleta = ''
        if (int(self.cidr) == 32):
            net_mask_binary = ['11111111', '11111111', '11111111', '11111111']
        else:
            try:
                for i in range(1, int(self.cidr)+1):
                    muleta += '1'
                    if(len(muleta) == 8):
                        net_mask_binary[tag] = muleta
                        muleta = ''
                        tag += 1
            except IndexError:
                print(colored("\n\t[!] Invalid CIDR", "red"))
                sys.exit(1)

            net_mask_binary[tag] = f"{muleta}{(8-len(muleta))*('0')}"
        return ".".join(net_mask_binary)

    def network_id(self, ip, netmask):
        network_id = ['0', '0', '0','0']
        muleta = ''
        for i in range(0,4):
            for a in range(0, 8):
                if (ip[i][a] == '1' and netmask[i][a] == '1'):
                    muleta += '1'
                else:
                    muleta += '0'
                
                if (len(muleta) == 8):
                    network_id[i] = muleta
                    muleta = ''
        return ".".join(network_id)

    def broadcast_address(self, ip):
        reversed_list = ip[::-1]
        template = ['00000000', '00000000', '00000000', '00000000']
        muletilla = ''
        tag = 0
        for i in range(1, 32-int(self.cidr)+1):
            muletilla += '1'
            if (len(muletilla) == 8):
                template[tag] = muletilla
                muletilla = ''
                tag += 1
        template[tag] = f"{muletilla}{(8-len(muletilla))*('0')}"
        muleta = ''
        broadcast_not_finished = ['0','0','0','0']
        for e in range(0,4):
            for n in range(0, 8):
                if (template[e][n] == '0' and reversed_list[e][::-1][n] == '0'):
                    muleta += '0'
                else:
                    muleta += '1'
                
                if (len(muleta) == 8):
                    broadcast_not_finished[e] = muleta
                    muleta = ''
        broadcast_binary = []
        for f in range(0,4):
            broadcast_binary.append(broadcast_not_finished[3-f][::-1])
        return ".".join(broadcast_binary)

    def to_decimal(self, binary):

        return int(binary, 2)

    def print_all(self, ip, netmask, network_id, broadcast, hosts):
        netmask_decimal = [f"{self.to_decimal(i)}" for i in netmask.split(".")]
        network_id_decimal = [f"{self.to_decimal(i)}" for i in network_id.split(".")]
        broadcast_decimal = [f"{self.to_decimal(i)}" for i in broadcast.split(".")]
        print(colored(f"\n\t\t[+] IP: {self.target} - Binary_IP: {ip}", 'blue'))
        print(colored(f"\t\t[+] NetMask: {'.'.join(netmask_decimal)} - Binary_NetMask: {netmask}", 'blue'))
        print(colored(f"\t\t[+] NetWork ID: {'.'.join(network_id_decimal)} - Binary_NetWork_ID: {network_id}", 'blue'))
        print(colored(f"\t\t[+] Broadcast Address: {'.'.join(broadcast_decimal)} - Binary_Broadcast_Address: {broadcast}", 'blue'))
        print(colored(f"\n\t\t[+] CIDR: {self.cidr} - Total Hosts: {hosts}", 'blue'))

    def make_request(self):

        hosts = self.get_total_hosts()
        try:
            binary_ip = self.convert_ip_to_binary()
        except ValueError:
            print(colored("\n\t[!] Bad format of IP","red"))
            sys.exit(1)
        net_mask_binary = self.calculate_netmask(binary_ip)
        network_id_binary = self.network_id(binary_ip.split("."), net_mask_binary.split("."))
        broadcast_address_binary = self.broadcast_address(binary_ip.split("."))

        self.print_all(binary_ip, net_mask_binary, network_id_binary, broadcast_address_binary, hosts)
