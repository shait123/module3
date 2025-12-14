#!/bin/bash
# Network Inventory Script
# Captures IP, Gateway, DNS, and Interface Speed
# Output saved to a log file

LOGFILE="/var/log/network_inventory.log"
DATE=$(date "+%Y-%m-%d %H:%M:%S")

{
echo "=============================="
echo "Network Inventory - $DATE"
echo "Hostname: $(hostname)"
echo "=============================="

# Default Interface
IFACE=$(ip route | awk '/default/ {print $5}' | head -n1)

echo "Interface        : $IFACE"

# IP Address
IP_ADDR=$(ip -4 addr show "$IFACE" | awk '/inet / {print $2}')
echo "IP Address       : $IP_ADDR"

# Gateway
GATEWAY=$(ip route | awk '/default/ {print $3}')
echo "Gateway          : $GATEWAY"

# DNS Servers
echo "DNS Servers      :"
awk '/^nameserver/ {print "  - "$2}' /etc/resolv.conf

# Interface Speed
if command -v ethtool &>/dev/null; then
    SPEED=$(ethtool "$IFACE" 2>/dev/null | awk -F': ' '/Speed/ {print $2}')
    echo "Interface Speed  : $SPEED"
else
    echo "Interface Speed  : ethtool not installed"
fi

echo ""
} >> "$LOGFILE"

echo "Network inventory saved to $LOGFILE"
