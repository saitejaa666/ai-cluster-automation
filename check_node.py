#!/usr/bin/env python3
import os
import socket

def check_disk():
    stat = os.statvfs('/')
    free = (stat.f_bavail * stat.f_frsize) / (1024**3)
    print(f"Free disk space: {free:.2f} GB")
    return free > 5

def check_hostname():
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")
    return True

if __name__ == "__main__":
    print("=== Node Health Check ===")
    disk_ok = check_disk()
    host_ok = check_hostname()
    
    if disk_ok and host_ok:
        print("Status: OK")
    else:
        print("Status: Needs attention")
