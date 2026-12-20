# Task 5 (optional): the whole strategy in one place with dictConfig, and passwords never logged
import logging                                         # Python's built-in logging
import logging.config                                  # configure everything from one dictionary
import os                                              # read environment variables
import re                                              # find passwords in messages
import requests                                        # for the webhook handler


class WebhookHandler(logging.Handler):                 # the same handler as Task 4
    def __init__(self, url):
        super().__init__()
        self.url = url

    def emit(self, record):
        try:
            requests.post(self.url, json={"text": self.format(record)}, timeout=5)
        except requests.RequestException:
            self.handleError(record)


class Redact(logging.Filter):                          # a filter: changes or drops a record before it is written
    def filter(self, record):
        record.msg = re.sub(r"(password|token|secret)=\S+", r"\1=*****", str(record.msg))   # hide the value
        return True                                    # True = keep the record


STRATEGY = {
    "version": 1,
    "formatters": {"plain": {"format": "%(asctime)s %(levelname)-8s %(name)s: %(message)s"},
                   "short": {"format": "autocor: %(levelname)s %(message)s"}},
    "filters": {"redact": {"()": Redact}},             # "()" = make an object of this class
    "handlers": {
        "screen": {"class": "logging.StreamHandler", "level": "INFO", "formatter": "plain", "filters": ["redact"]},
        "file": {"class": "logging.handlers.RotatingFileHandler", "filename": "autocor.log", "maxBytes": 1000000,
                 "backupCount": 3, "level": "DEBUG", "formatter": "plain", "filters": ["redact"]},
        "syslog": {"class": "logging.handlers.SysLogHandler", "level": "WARNING", "formatter": "short",
                   "address": [os.environ.get("SYSLOG_HOST", "127.0.0.1"), int(os.environ.get("SYSLOG_PORT", "514"))],
                   "filters": ["redact"]},
        "chat": {"()": WebhookHandler, "url": os.environ["WEBHOOK_URL"], "level": "ERROR", "formatter": "short",
                 "filters": ["redact"]},
    },
    "loggers": {"autocor": {"level": "DEBUG", "handlers": ["screen", "file", "syslog", "chat"]}},
}

logging.config.dictConfig(STRATEGY)                    # apply it
log = logging.getLogger("autocor")

log.debug("login user=netops password=Secr3t!")        # file only, and the password is hidden
log.info("cat8Kv71: ospf 104 configured")              # screen + file
log.warning("cat8Kv72: neighbor not FULL after 40 s")  # screen + file + syslog
log.error("cat8Kv72: deploy failed")                   # screen + file + syslog + chat
