# Task 2: everything (DEBUG too) to a file that rotates; INFO and above to the screen
import logging                                         # Python's built-in logging
from logging.handlers import RotatingFileHandler       # a file that never grows too big

log = logging.getLogger("autocor")                     # our app's logger
log.setLevel(logging.DEBUG)                            # the logger lets everything through; handlers filter
fmt = logging.Formatter("%(asctime)s %(levelname)-8s %(name)s: %(message)s")   # one format for both

screen = logging.StreamHandler()                       # handler 1: the terminal
screen.setLevel(logging.INFO)                          # INFO and above
screen.setFormatter(fmt)
log.addHandler(screen)

file = RotatingFileHandler("autocor.log",              # handler 2: a file
                           maxBytes=1_000_000,         # at 1 MB: autocor.log -> autocor.log.1, start a new one
                           backupCount=3)              # keep autocor.log.1 to .3, delete older
file.setLevel(logging.DEBUG)                           # everything
file.setFormatter(fmt)
log.addHandler(file)

log.debug("GET /restconf/data/Cisco-IOS-XE-native:native/router")   # file only
log.info("cat8Kv71: ospf 104 configured")              # file and screen
