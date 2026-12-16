#!/usr/bin/env python3

from concurrent.futures import ThreadPoolExecutor
from passlib.hash import lmhash
from termcolor import colored

import sys, signal, argparse, hashlib

class Hash_Crack:

    def __init__(self, mode, password_file, wordlist_file):
        self.mode = mode
        self.psf = self.open_file(password_file)
        self.wlf = self.open_file(wordlist_file)

        signal.signal(signal.SIGINT, self.def_handler)

    def def_handler(self, sig, frame):

        print(colored("\n\t[!] Exiting...", "red"))
        sys.exit(1)

    def open_file(self, file):

        temp_var = []
        if "," in file:
            for data in file.split(","):
                temp_var.append(data.strip())
        else:
            try:
                with open(file, 'r', errors='ignore') as data_extracted:
                    for data in data_extracted.readlines():
                        temp_var.append(data.strip("\n"))
            except Exception as er:
                print(colored(f"\n\t[!] Could not continue due to {er}","red"))
                sys.exit(1)
        return temp_var

    def print_hashes_users(self):

        print(colored(f"\n{'-'*20} Hashes to Crack {'-'*20}\n", "red"))
        for hashed_passwd in self.psf:
            print(colored(f"\t[+] HASH: {hashed_passwd}", "blue"))
        print("\n")

    def crack_md5(self, password):

        for crack_pass in self.wlf:
            try:
                if(password == hashlib.md5(crack_pass.encode()).hexdigest()):
                    print(colored(f"\t[+] MD5 HASH: {password} - Password: {crack_pass}","green"))
                    break
            except UnicodeError:
                continue

    def crack_sha1(self, password):

        for crack_pass in self.wlf:
            try:
                if(password == hashlib.sha1(crack_pass.encode()).hexdigest()):
                    print(colored(f"\t[+] SHA1 HASH: {password} - Password: {crack_pass}","green"))
                    break
            except UnicodeError:
                continue
    
    def crack_lm(self, password):

        for crack_pass in self.wlf:
            try:
                if(password == lmhash.hash(crack_pass)):
                    print(colored(f"\t[+] LM HASH: {password} - Password: {crack_pass}","green"))
                    break
            except UnicodeError:
                continue

    def cracking_hashes(self):

        self.print_hashes_users()

        match self.mode:

            case "MD5":
                print(colored(f"{'-'*20} Cracked MD5 Hashes{'-'*20}\n", "yellow"))
                with ThreadPoolExecutor(max_workers=100) as worker:
                    worker.map(self.crack_md5, self.psf)
            case "SHA1":
                print(colored(f"{'-'*20} Cracked SHA1 Hashes{'-'*20}\n", "yellow"))
                with ThreadPoolExecutor(max_workers=100) as worker:
                    worker.map(self.crack_sha1, self.psf)
            case "LM":
                print(colored(f"{'-'*20} Cracked LM Hashes{'-'*20}\n", "yellow"))
                with ThreadPoolExecutor(max_workers=100) as worker:
                    worker.map(self.crack_lm, self.psf)
