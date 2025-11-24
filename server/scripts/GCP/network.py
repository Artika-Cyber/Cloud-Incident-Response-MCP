from google.cloud import compute_v1
import logging

def isolate_vpc(project_id, vpc_name):
    try:
        firewall_client = compute_v1.FirewallsClient()
        for direction in ["INGRESS", "EGRESS"]:
            rule = compute_v1.Firewall(
                name=f"isolate-{vpc_name.lower()}-{direction.lower()}",
                network=f"projects/{project_id}/global/networks/{vpc_name}",
                direction=direction,
                denied=[compute_v1.Denied(I_p_protocol="all")],
                priority=1000
            )
            firewall_client.insert(project=project_id, firewall_resource=rule)
        logging.info(f"VPC {vpc_name} isolated.")
    except Exception as e:
        logging.error(f"Error while isolating VPC {vpc_name}", exc_info=True)
        raise