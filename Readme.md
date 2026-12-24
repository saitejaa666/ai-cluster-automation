# Infrastructure Automation Framework for AI Clusters

Simple Ansible-based automation for provisioning and basic health checking of AI cluster nodes.

## Files
- site.yml - Main playbook
- check_node.py - Basic node health check script

## Example inventory (hosts.ini)
[ai_nodes]
node1 ansible_host=192.168.1.10
node2 ansible_host=192.168.1.11

## How to run
ansible-playbook -i hosts.ini site.yml
Note: The example inventory and outputs shown here are illustrative only and do not represent real cluster data.
