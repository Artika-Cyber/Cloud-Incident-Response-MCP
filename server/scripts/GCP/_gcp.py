from google.cloud import compute_v1, storage, iam_admin_v1
from googleapiclient import discovery
from google.oauth2 import service_account
import datetime

# Initialize clients (assuming Application Default Credentials or service account)
compute = compute_v1.InstancesClient()
disks = compute_v1.DisksClient()
snapshots = compute_v1.SnapshotsClient()
storage_client = storage.Client()
iam_service = discovery.build('iam', 'v1')
identity_service = discovery.build('cloudidentity', 'v1')

# -------- Isolate VM --------
def isolate_vm(project_id, zone, vm_name):
    instance = compute.get(project=project_id, zone=zone, instance=vm_name)
    for nic in instance.network_interfaces:
        compute.detach_network_interface(
            project=project_id, zone=zone, instance=vm_name, device_name=nic.name
        )
    print(f"VM '{vm_name}' isolated.")

# -------- Isolate VPC --------
def isolate_vpc(project_id, vpc_name):
    firewall_client = compute_v1.FirewallsClient()
    for direction in ["INGRESS", "EGRESS"]:
        rule = compute_v1.Firewall(
            name=f"isolate-{vpc_name.lower()}-{direction.lower()}",
            network=f"projects/{project_id}/global/networks/{vpc_name}",
            direction=direction,
            denied=[compute_v1.FirewallDenied(I_p_protocol="all")],
            priority=1000
        )
        firewall_client.insert(project=project_id, firewall_resource=rule)
    print(f"VPC '{vpc_name}' isolated.")

# -------- Snapshot VM --------
def snapshot_vm(project_id, zone, vm_name):
    instance = compute.get(project=project_id, zone=zone, instance=vm_name)
    date = datetime.datetime.utcnow().strftime("%Y%m%d")
    for disk in instance.disks:
        snapshot = compute_v1.Snapshot(name=f"{disk.device_name}-snapshot-{date}")
        disks.create_snapshot(
            project=project_id, zone=zone, disk=disk.source.split('/')[-1],
            snapshot_resource=snapshot
        )
    print(f"Snapshots created for VM '{vm_name}'.")

# -------- Delete IAM key --------
def delete_iam_key(service_account_email, key_id):
    key_name = f"projects/-/serviceAccounts/{service_account_email}/keys/{key_id}"
    iam_service.projects().serviceAccounts().keys().delete(name=key_name).execute()
    print(f"IAM key '{key_id}' deleted for '{service_account_email}'.")

# -------- Change user password --------
def change_user_password(user_email, new_password):
    # Requires Cloud Identity Admin permissions
    user_name = f"customers/my_customer/users/{user_email}"
    body = {"password": new_password}
    identity_service.customers().users().patch(name=user_name, body=body).execute()
    print(f"Password updated for user '{user_email}'.")

# -------- Set Storage bucket private --------
def set_bucket_private(bucket_name):
    bucket = storage_client.bucket(bucket_name)
    bucket.iam_configuration.uniform_bucket_level_access_enabled = True
    bucket.patch()
    policy = bucket.get_iam_policy(requested_policy_version=3)
    policy.bindings = [b for b in policy.bindings if b['role'] != 'roles/storage.objectViewer']
    bucket.set_iam_policy(policy)
    print(f"Bucket '{bucket_name}' set to private.")


# -------- Example usage --------
if __name__ == "__main__":
    project = "my-project-id"
    zone = "us-central1-a"
    isolate_vm(project, zone, "my-vm")
    isolate_vpc(project, "my-vpc")
    snapshot_vm(project, zone, "my-vm")
    delete_iam_key("service-account@my-project-id.iam.gserviceaccount.com", "KEY_ID_HERE")
    change_user_password("user@example.com", "StrongNewPass123!")
    set_bucket_private("my-bucket")
