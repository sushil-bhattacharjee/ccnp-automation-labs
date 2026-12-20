# practice_env.sh: for the Practice terminal only (software-automation). Run it with:  source practice_env.sh
# It sets the variables the scripts read, from YOUR lab (each student has their own CML IP and ports).
# On the lab workstation you do not need it: there the variables are already set.

[ -f ~/.lab/env ] && source ~/.lab/env                      # your lab's details, written when you open the terminal
if [ -z "$CML_IP" ]; then                                   # no CML IP = your routers/switches are not running
    echo "No running routers/switches. Start them under Lab devices, open a NEW terminal pane, then run this again."
    return 1 2>/dev/null                                    # stop here (return, not exit: exit would close your terminal)
fi
export DEVICE_USERNAME="$USERNAME"                          # the router username, under the name the scripts use
export DEVICE_PASSWORD="$PASSWORD"                          # the router password, under the name the scripts use
export CAT8KV71="$CML_IP:$CAT8KV71_RESTCONF_PORT"           # cat8Kv71 for RESTCONF, e.g. 192.168.96.200:14431
export CAT8KV72="$CML_IP:$CAT8KV72_RESTCONF_PORT"           # cat8Kv72 for RESTCONF, e.g. 192.168.96.200:14432
echo "OK: $DEVICE_USERNAME  cat8Kv71=$CAT8KV71  cat8Kv72=$CAT8KV72"   # check (the password is not shown)
