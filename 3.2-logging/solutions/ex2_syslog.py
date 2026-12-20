# Exercise 2: send ERROR and above to the syslog server at SYSLOG_HOST, port SYSLOG_PORT, facility local5
import logging
import os
from logging.handlers import SysLogHandler               # the syslog handler class

log = logging.getLogger("autocor")
log.setLevel(logging.INFO)
h = SysLogHandler(address=(os.environ.get("SYSLOG_HOST", "127.0.0.1"), int(os.environ.get("SYSLOG_PORT", "514"))),
                  facility=SysLogHandler.LOG_LOCAL5)   # facility local5
h.setLevel(logging.ERROR)                               # ERROR and above
h.setFormatter(logging.Formatter("autocor: %(levelname)s %(message)s"))
log.addHandler(h)

log.warning("not sent")
log.error("cat8Kv72: deploy failed")
