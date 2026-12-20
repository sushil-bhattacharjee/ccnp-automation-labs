# Exercise 1: the screen shows INFO and above, the file errors.log only ERROR and above
import logging
from logging.handlers import RotatingFileHandler

log = logging.getLogger("autocor")
log.setLevel(logging.____)                             # TODO: let everything through the logger
fmt = logging.Formatter("%(asctime)s %(levelname)-8s %(message)s")

screen = logging.StreamHandler()
screen.setLevel(logging.INFO)
screen.setFormatter(fmt)
log.addHandler(screen)

file = RotatingFileHandler("errors.log", maxBytes=500_000, backupCount=2)
file.setLevel(logging.____)                            # TODO: only errors and worse
file.setFormatter(fmt)
log.____(file)                                         # TODO: attach the handler to the logger

log.info("cat8Kv71: ok")                               # screen only
log.error("cat8Kv72: timeout")                         # screen and errors.log
