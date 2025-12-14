#write a python wrapper that accepts a list of services (e.g. ['httpd','mariadb']) and ensure they are running and enable on boot 

import subprocess 
import sys

def run(cmd):
    return subprocess.run(
        cmd, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    ).returncode == 0
def ensure_service(service):
    svc = f"{service}.service"

    #enable at boot
    run(["systemctl","enable",svc])

    # start if not running
    if not run(["systemctl","is-active","--quiet",svc]):
        run(["systemclt","start",svc])

def main(services):
    for service in services:
        ensure_service(service)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 m3t1.py httpd mariadb")
        sys.exit(1)

    main(sys.argv[1:])