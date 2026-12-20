# A tiny syslog server for practice: prints every message it gets (UDP)
import socket                                          # low-level network
import sys                                             # read the port from the command line

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5514   # 5514: ports below 1024 need root
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)   # UDP
s.bind(("127.0.0.1", PORT))
print(f"syslog receiver on udp/{PORT}", flush=True)
while True:
    data, addr = s.recvfrom(4096)                      # one syslog message
    print(data.decode(errors="replace").rstrip("\x00"), flush=True)   # <PRI>text, PRI = facility*8 + severity
