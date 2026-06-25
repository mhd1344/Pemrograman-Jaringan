#!/usr/bin/env python3
"""Lab 07: Multi-Device SSH to MikroTik using paramiko."""

import argparse
import paramiko
import sys
from datetime import datetime  # <-- Modifikasi: Import modul waktu

def run_multi_ssh(hosts, user, pwd, port=22, default_cmd='ip address print'):
    for hostname in hosts:
        # Logika OS Detection
        if '203' in hostname:
            command = 'ls -l'
        else:
            command = default_cmd

        # Modifikasi: Mengambil waktu eksekusi secara dinamis
        waktu_eksekusi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("\n==================================================")
        print(f"Waktu Eksekusi : {waktu_eksekusi}")
        print(f"Target Host    : {hostname}")
        print(f"Perintah       : {command}")
        print("==================================================")

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(hostname, port=port, username=user, password=pwd, timeout=10)
            stdin, stdout, stderr = client.exec_command(command)

            out = stdout.read().decode('utf-8', errors='ignore')
            err = stderr.read().decode('utf-8', errors='ignore')

            print(out)
            if err:
                print('STDERR:', err)
            print('-' * 50)

        except Exception as exc:
            print(f'Error connecting to {hostname}: {exc}', file=sys.stderr)
            print('-' * 50)
        finally:
            try:
                client.close()
            except Exception:
                pass

def parse_args():
    parser = argparse.ArgumentParser(description='Multi-host SSH script for Lab 07')
    parser.add_argument('-H', '--hosts', nargs='+', default=[
        '192.168.56.2', '192.168.56.3'],
                        help='List of hosts to connect to')
    parser.add_argument('-u', '--user', default='admin', help='SSH username')
    parser.add_argument('-p', '--password', default='1234', help='SSH password')
    parser.add_argument('-P', '--port', type=int, default=22, help='SSH port')
    parser.add_argument('-c', '--command', default='ip address print', help='Default command to run on non-Linux hosts')
    return parser.parse_args()

def main():
    args = parse_args()
    run_multi_ssh(args.hosts, args.user, args.password, port=args.port, default_cmd=args.command)

if __name__ == '__main__':
    main()