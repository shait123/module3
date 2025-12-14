cronjob (crontab)

Used for recurring scheduled tasks
Runs in background via cron daemon
Time-based execution (minute, hour, day, month, weekday)
 
edit crontab - crontab -e
list jobs - crontab -l 

at (One-time Tasks)
Used for one-time job execution
Requires atd service running
systemd Timers (Modern Cron Replacement)

Uses systemd units
Event-driven & time-driven
Better logging and reliability

Components
.service → What to run
.timer → When to run