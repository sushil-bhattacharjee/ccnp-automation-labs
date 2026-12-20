# Task 4: send ERROR and above to a chat webhook (Webex, Slack, Teams workflow...)
import logging                                         # Python's built-in logging
import os                                              # read environment variables
import requests                                        # HTTP library


class WebhookHandler(logging.Handler):                 # our own handler: one POST per log record
    def __init__(self, url):
        super().__init__()                             # set up the normal handler parts
        self.url = url                                 # where to POST

    def emit(self, record):                            # logging calls this for every record that passes
        try:
            requests.post(self.url, json={"text": self.format(record)}, timeout=5)   # {"text": "..."}
        except requests.RequestException:              # the chat is down: never crash the automation
            self.handleError(record)                   # logging prints a short note to stderr


URL = os.environ["WEBHOOK_URL"]                        # the webhook URL is a secret: keep it out of the code
log = logging.getLogger("autocor")                     # our app's logger
log.setLevel(logging.INFO)

hook = WebhookHandler(URL)                             # our handler
hook.setLevel(logging.ERROR)                           # only ERROR and above: nobody wants a chat message per step
hook.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
log.addHandler(hook)

log.info("cat8Kv71: ospf 104 configured")              # not sent
log.error("cat8Kv72: 401 Unauthorized, deploy stopped")   # sent to the chat
