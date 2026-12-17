<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

# HackTool.py
Own Tool That provides you various functions such as PortScanner, Hashcrack, and eventually more.

# Help
## Print Help Pannel

```bash
./hacktool.py -h
```

## Use the Port Scanner
You can choose 3 ways to scan ports, only one port -p 80 :: some port -p 22,23,24 :: a range of ports 1-1000.

```bash
./hacktool.py -m PortScanner -t 10.10.10.10 -p 80 
```

## Use Hash Crack
If you want to use this function, you will have to have the hashed passwords (passwords to crack) into a file separated by \r.

```bash
./hacktool.py -m HashCrack -hm MD5 -t passwords_to_crack.txt -p wordlist.txt 
```

## Use Subnetting
Give your IPV4 HOST and your CIDR

```bash
./hacktool.py -m SubnettingTool -t 10.10.10.10 -p 24 
```

<br>
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif"><br><br>
