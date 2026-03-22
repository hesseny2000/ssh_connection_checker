#!/usr/bin/env python
# -*- coding: utf-8 -*-
#Python 2.6 Compatible Script
import paramiko
import socket

# SSH credentials
USERNAME = "your_username"
PASSWORD = "your_password"

INPUT_FILE = "devices.txt"
OUTPUT_FILE = "ssh_results.txt"

TIMEOUT = 5


def test_ssh(ip):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=ip,
            username=USERNAME,
            password=PASSWORD,
            timeout=TIMEOUT,
            banner_timeout=TIMEOUT,
            allow_agent=False,
            look_for_keys=False
        )
        client.close()
        return "SUCCESS"

    except paramiko.AuthenticationException:
        return "AUTH_FAILED"

    except paramiko.SSHException:
        return "SSH_ERROR"

    except socket.timeout:
        return "TIMEOUT"

    except Exception:
        return "FAILED"


def main():
    results = []

    try:
        f = open(INPUT_FILE, "r")
        devices = f.readlines()
        f.close()
    except:
        print "Error reading input file"
        return

    for line in devices:
        ip = line.strip()
        if ip == "":
            continue

        print "Testing %s ..." % ip
        result = test_ssh(ip)
        print "%s -> %s" % (ip, result)

        results.append("%s,%s" % (ip, result))

    try:
        f = open(OUTPUT_FILE, "w")
        f.write("IP,STATUS\n")
        for r in results:
            f.write(r + "\n")
        f.close()
    except:
        print "Error writing output file"
        return

    print "\nDone. Results saved to %s" % OUTPUT_FILE


if __name__ == "__main__":
    main()
