# ssh_connection_checker
This script is a lightweight SSH connectivity tester written in Python 2.6 and 3.11, designed for legacy environments such as Red Hat Enterprise Linux 6.9. and rehl 9

It reads a list of device IP addresses from a file, attempts to establish an SSH connection using predefined credentials, and records the connection status for each device.

⚙️ Features
Supports Python 2.6.6
Works on legacy systems (RHEL 6.x)
Handles common SSH issues gracefully (no script crash)
Classifies connection results:
SUCCESS
AUTH_FAILED
SSH_ERROR
TIMEOUT
FAILED

📂 ***Project Structure***
.
├── ssh_test.py        # Main script
├── devices.txt        # Input file (list of IPs)
└── ssh_results.txt    # Output results



***Input File Format (devices.txt) ***
Each line should contain one IP address:

192.168.1.1
192.168.1.2
10.10.10.1

Configuration
Edit the script and update SSH credentials:
USERNAME = "your_username"
PASSWORD = "your_password"



***Handle Errors (Important)***

Other handled cases:
"except paramiko.AuthenticationException:
    return "AUTH_FAILED""
    
SSH protocol errors
Connection timeout
Unexpected failures
