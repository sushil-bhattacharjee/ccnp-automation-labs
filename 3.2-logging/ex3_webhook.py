# Exercise 3: a webhook handler that sends CRITICAL only, as {"markdown": "**CRITICAL** ..."} (Webex style)
import logging
import os
import requests


class WebhookHandler(logging.Handler):
    def __init__(self, url):
        super().__init__()
        self.url = url

    def ____(self, record):                            # TODO: the method logging calls for each record
        try:
            requests.post(self.url, json={"markdown": f"**{record.levelname}** {record.getMessage()}"}, timeout=5)
        except requests.RequestException:
            self.handleError(record)


log = logging.getLogger("autocor")
log.setLevel(logging.INFO)
hook = WebhookHandler(os.environ["____"])              # TODO: the URL from the environment
hook.setLevel(logging.____)                            # TODO: CRITICAL only
log.addHandler(hook)

log.error("not sent")
log.critical("no device reachable, stopping")
