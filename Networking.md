Network Manager is the default network management service on most modern linux distros (RHEL, CentOS, Ubuntu)
it automatically manages: Ethernet, wifi, vpn

Replaces manual config of:
/etc/sysconfig/network-scripts/
/etc/network/interfaces
runs as: NetworkManager.service

Network Manager supports dynamic & static IP
handles network changer automcatically 
integrate with DNS, routing, firewall

nmcli - command line interface to network manager
used in servers, automation, scripts

nmtui
Text-based UI tool for NetworkManager
Used to configure network without GUI
Runs in terminal using curses interface
