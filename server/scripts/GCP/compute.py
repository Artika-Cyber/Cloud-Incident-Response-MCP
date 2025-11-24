
from google.cloud import compute_v1
import logging
import datetime

def isolate_vm(project_id, zone, vm_name):
    try:
        compute = compute_v1.InstancesClient()

        instance = compute.get(instance=vm_name, project=project_id, zone=zone)
        for nic in instance.network_interfaces:
            compute.delete_network_interface(
                project=project_id, zone=zone, instance=vm_name, network_interface_name=nic.name
            )
        
        logging.info(f"VM {vm_name} isolated.")
    except Exception as e:
            logging.error(f'Error while isolating {vm_name}', exc_info=True)
            raise

def snapshot_vm(project_id, zone, vm_name):
    try:
        compute = compute_v1.InstancesClient()
        disks = compute_v1.DisksClient()

        instance = compute.get(project=project_id, zone=zone, instance=vm_name)
        date = datetime.datetime.utcnow().strftime("%Y%m%d")
        for disk in instance.disks:
            snapshot_name = f"{disk.device_name}-snapshot-{date}"
            snapshot = compute_v1.Snapshot(name=snapshot_name)
            response = disks.create_snapshot(
                project=project_id, zone=zone, disk=disk.source.split('/')[-1],
                snapshot_resource=snapshot
            )
        print(f"Snapshot {snapshot_name} created for VM {vm_name}")
    except Exception as e:
        logging.error("Error while creating snapshot for VM {vm_name}")
        raise