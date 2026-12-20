# Task 1: log levels and a format with the time
import logging                                         # Python's built-in logging

logging.basicConfig(level=logging.INFO,                # show INFO and above (DEBUG is hidden)
                    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s")   # time, level, logger name, text
log = logging.getLogger("autocor")                     # one named logger for our app

log.debug("payload: {...}")                            # DEBUG: details for you while you build it (hidden here)
log.info("cat8Kv71: PATCH ospf 104 sent")              # INFO: normal progress
log.warning("cat8Kv72: slow answer (4.8 s)")           # WARNING: worked, but look at it
log.error("cat8Kv72: 401 Unauthorized")                # ERROR: this step failed
log.critical("no device reachable, stopping")          # CRITICAL: the whole run failed
