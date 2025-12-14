#!/usr/bin/env python3
"""
Programmatically add a nightly backup cron job
(no manual editor involved)
"""

import subprocess

CRON_JOB = "0 2 * * * /usr/local/bin/backup.sh"

def add_cron_job(job):
    # Get existing crontab (if any)
    result = subprocess.run(
        ["crontab", "-l"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True
    )

    existing_cron = result.stdout if result.returncode == 0 else ""

    # Avoid duplicate entries
    if job in existing_cron:
        print("Cron job already exists")
        return

    new_cron = existing_cron + job + "\n"

    # Install updated crontab
    subprocess.run(
        ["crontab", "-"],
        input=new_cron,
        text=True,
        check=True
    )

    print("Nightly backup cron job added successfully")

if __name__ == "__main__":
    add_cron_job(CRON_JOB)
