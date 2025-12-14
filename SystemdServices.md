systemd is init system and service manager used by modern linux distribution. 
it is first userspace process(PID 1)
roles: starting/stopping services
managing dependencies 
paralles service startup
logging(via journald)
boot optimization 
resource control(cgroups)

systemctl is the control interface to systemd.
used to manage units at runtime and boot time.

mask completely prevents a service from starting.
Even manual starts will fail.
Used for security & stability.
systemctl mask firewalld
systemctl unmask firewalld

Custom Services - run custom scripts 
manage in-house apps , 
replace cron jobs , 
apply resource limits

Custom Service Example
[Unit]
Description=Backup Script
After=network.target

[Service]
Type=oneshot
ExecStart=/usr/local/bin/backup.sh

[Install]
WantedBy=multi-user.target

Reload:
systemctl daemon-reload


System-analyze - diagnostic tool to measure and optmize boot performance. works by analyzing unit activation timestamps.
Overall Boot Time
systemd-analyze:Kernel time
Initramfs time
Userspace time

Blame(slow services)
systemd-analyze blame:
shows time spent starting each unit
useful to identify bottlenecks

critical chain
systemd-analyze critical-chain
show dependency path causing delays
highlights blocking services

boot graph 
systemd-analyze plot > boot.svg
visual timeline of boot 
parallel vs sequential units

journactl - centralized logging for systemd services 
binary logs
journactl -u nginx
journactl -xe