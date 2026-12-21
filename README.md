# ccnp-automation-labs

The lab files for the **CCNP Automation** course at [ccnp-automation.hitech007.ai](https://ccnp-automation.hitech007.ai/):
one folder per lab. Each chapter page says which folder it uses and how to run it.

## Get the labs

```bash
git clone https://github.com/sushil-bhattacharjee/ccnp-automation-labs.git ~/ccnp-automation-labs   # once
git -C ~/ccnp-automation-labs pull                                                                   # later: get updates
cp -r ~/ccnp-automation-labs/1.6-rest-api ~/ && cd ~/1.6-rest-api                                    # one lab, in your home folder
```

Copying a lab to your home folder keeps your own changes apart: a later `git pull` never overwrites your work.

## The labs

| Folder | Chapter page |
|---|---|
| [`1.1-ansible/`](1.1-ansible/) | [1.1 Ansible: Guided Lab](https://ccnp-automation.hitech007.ai/ch1/1.1-ansible/lab) |
| [`1.1-mock/`](1.1-mock/) | [1.1 Ansible: Lab Mock](https://ccnp-automation.hitech007.ai/ch1/1.1-ansible/lab-mock) |
| [`1.2-mock/`](1.2-mock/) | [1.2 Terraform: Lab Mock](https://ccnp-automation.hitech007.ai/ch1/1.2-terraform/lab-mock) |
| [`1.2-terraform/`](1.2-terraform/) | [1.2 Terraform: Guided Lab](https://ccnp-automation.hitech007.ai/ch1/1.2-terraform/lab) |
| [`1.3-mock/`](1.3-mock/) | [1.3 RESTCONF: Lab Mock](https://ccnp-automation.hitech007.ai/ch1/1.3-restconf/lab-mock) |
| [`1.3-restconf/`](1.3-restconf/) | [1.3 RESTCONF: Guided Lab](https://ccnp-automation.hitech007.ai/ch1/1.3-restconf/lab) |
| [`1.4-mock/`](1.4-mock/) | [1.4 Python: Lab Mock](https://ccnp-automation.hitech007.ai/ch1/1.4-python/lab-mock) |
| [`1.4-python/`](1.4-python/) | [1.4 Python: Guided Lab](https://ccnp-automation.hitech007.ai/ch1/1.4-python/lab) |
| [`1.5-approach/`](1.5-approach/) | [1.5 Choosing an approach: Decision Lab](https://ccnp-automation.hitech007.ai/ch1/1.5-approach/lab) |
| [`1.6-rest-api/`](1.6-rest-api/) | [1.6 Consuming REST APIs: authentication, pagination, rate limits, errors](https://ccnp-automation.hitech007.ai/ch1/1.6-rest-api/rest-api) |
| [`1.7-netmiko/`](1.7-netmiko/) | [1.7 CLI with Netmiko: show, config, save](https://ccnp-automation.hitech007.ai/ch1/1.7-netmiko/netmiko) |
| [`1.8-netconf/`](1.8-netconf/) | [1.8 NETCONF with ncclient: show, config, save](https://ccnp-automation.hitech007.ai/ch1/1.8-netconf/netconf) |
| [`2.3-pipeline/`](2.3-pipeline/) | [2.3 A GitLab CI/CD pipeline to deploy OSPF](https://ccnp-automation.hitech007.ai/ch2/2.3-gitlab-ci/pipeline) |
| [`2.3-starter/`](2.3-starter/) | [2.3 A GitLab CI/CD pipeline to deploy OSPF](https://ccnp-automation.hitech007.ai/ch2/2.3-gitlab-ci/pipeline) |
| [`2.4-cml/`](2.4-cml/) | [2.4 Test with a CML simulation: the CML REST API](https://ccnp-automation.hitech007.ai/ch2/2.4-cml/cml-api) |
| [`2.5-compose/`](2.5-compose/) | [2.5 Interpret a Docker Compose file: services, networks, volumes, links](https://ccnp-automation.hitech007.ai/ch2/2.5-compose/compose) |
| [`2.6-netbox/`](2.6-netbox/) | [2.6 Integrate a source of truth: NetBox](https://ccnp-automation.hitech007.ai/ch2/2.6-netbox/source-of-truth) |
| [`3.2-logging/`](3.2-logging/) | [3.2 A logging strategy: screen, file, syslog, webhook](https://ccnp-automation.hitech007.ai/ch3/3.2-logging/logging) |
| [`3.4-pyats/`](3.4-pyats/) | [3.4 Change validation with pyATS CLI tools](https://ccnp-automation.hitech007.ai/ch3/3.4-pyats/change-validation) |
| [`3.6-secure-coding/`](3.6-secure-coding/) | [3.6 Secure coding: input validation, authentication, secrets](https://ccnp-automation.hitech007.ai/ch3/3.6-secure-coding/secure) |
| [`4.1-ai-code/`](4.1-ai-code/) | [4.1 AI-assisted code: benefits and risks](https://ccnp-automation.hitech007.ai/ch4/4.1-ai-code/ai-code) |
| [`4.3-mcp/`](4.3-mcp/) | [4.3 An MCP server with FastMCP](https://ccnp-automation.hitech007.ai/ch4/4.3-mcp/mcp-server) |
| [`4.4-agent/`](4.4-agent/) | [4.4 A conversational agent with an LLM](https://ccnp-automation.hitech007.ai/ch4/4.4-agent/agent) |
| [`4.5-accuracy/`](4.5-accuracy/) | [4.5 Evaluate the accuracy of AI recommendations](https://ccnp-automation.hitech007.ai/ch4/4.5-ai-accuracy/accuracy) |
| [`data-formats-convert/`](data-formats-convert/) | [data : Data formats](https://ccnp-automation.hitech007.ai/foundations/data-formats) |

## Secrets

Nothing here holds a real password, key or token. Labs read them from environment variables or ask for them
(`read -rsp`, `getpass`); never write yours into these files.
