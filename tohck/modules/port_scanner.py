#!/usr/bin/env python3

import re, sys, signal, socket

from concurrent.futures import ThreadPoolExecutor
from termcolor import colored

class PortScanner:

    def __init__(self, ip, port):
        self.ip = ip
        self.formatted_ports = self.check_format_port(port)
        self.open_process = []

        signal.signal(signal.SIGINT, self.def_handler)

    def def_handler(self, sig, frame):

        print(colored("\n\t[!] Exiting...","red"))
        for process in self.open_process:
            process.close()
        sys.exit(1)

    def check_format_port(self, port):

        if '-' in port:
            start, end = map(int, port.split("-"))
            return range(start, end+1)
        elif ',' in port:
            return map(int, port.split(","))
        elif re.match(r'^[0-9]+$', port):
            return (int(port),)
        else:
            print(colored("\n\t[!] Bad format of ip", "red"))

    def open_socket(self):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)

        self.open_process.append(s)

        return s

    def scan_ports(self, ports):

        s = self.open_socket()

        try:
            s.connect((self.ip, ports))
            print(colored(f"\t[+] Open port: {ports}","green"))
        except (socket.timeout, ConnectionRefusedError):
            pass
        finally:
            s.close()

    def port_scanner(self):

        print(colored(f"\n[-] Host: {self.ip} :: Payload: {self.formatted_ports}\n","blue"))
        with ThreadPoolExecutor(max_workers=100) as worker:
            worker.map(self.scan_ports, self.formatted_ports)
