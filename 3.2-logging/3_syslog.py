# Task 3: send WARNING and above to a syslog server
import logging                                         # Python's built-in logging
import os                                              # read environment variables
from logging.handlers import SysLogHandler             # sends to syslog over UDP

HOST = os.environ.get("SYSLOG_HOST", "127.0.0.1")      # the syslog server
PORT = int(os.environ.get("SYSLOG_PORT", "514"))       # 514 is the standard port

log = logging.getLogger("autocor")                     # our app's logger
log.setLevel(logging.INFO)                             # INFO and above reach the handlers

syslog = SysLogHandler(address=(HOST, PORT),           # (host, port): UDP by default
                       facility=SysLogHandler.LOG_LOCAL0)   # local0: a facility free for applications
syslog.setLevel(logging.WARNING)                       # only WARNING and above go to syslog
syslog.setFormatter(logging.Formatter("autocor: %(levelname)s %(message)s"))   # syslog adds its own time
log.addHandler(syslog)

log.info("cat8Kv71: ospf 104 configured")              # not sent (INFO < WARNING)
log.warning("cat8Kv72: neighbor not FULL after 40 s")  # sent
log.error("cat8Kv72: deploy failed")                   # sent
