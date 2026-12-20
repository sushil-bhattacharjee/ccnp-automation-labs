# redact.py: remove secrets from a config before you paste it into any AI tool
import re                                              # patterns
import sys                                             # the file name from the command line

RULES = [  # (pattern, replacement): the secret part becomes <removed>
    (r"(secret|password) (\d )?\S+", r"\1 \2<removed>"),          # enable secret, username ... secret / password
    (r"(snmp-server community) \S+", r"\1 <removed>"),            # SNMP community strings
    (r"(key) (\d )?\S+", r"\1 \2<removed>"),                      # TACACS/RADIUS/OSPF keys
    (r"(description .*\()customer [^)]*\)", r"\1customer <removed>)"),   # customer names: also private
]

text = open(sys.argv[1]).read()                        # the config to clean
for pattern, replacement in RULES:
    text = re.sub(pattern, replacement, text)          # replace every match
print(text, end="")                                    # paste THIS, never the original
