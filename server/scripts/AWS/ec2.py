import boto3
import random
import requests
import logging

def isolate_vm(instance_id):
    try:
        ec2_client = boto3.client('ec2')
        detach_vm_iam_role(ec2_client, instance_id)
        isolate_vm_with_sg(ec2_client, instance_id)
        logging.info(f"Isolated VM {instance_id}")
    except Exception as e:
        logging.error("Error while isolating", exc_info=True)
        raise

def detach_vm_iam_role(ec2_client, instance_id):
    response = ec2_client.describe_iam_instance_profile_associations(
        Filters=[
            {
                'Name': 'instance-id',
                'Values': [
                    instance_id,
                ]
            },
        ]
    )

    for association in response['IamInstanceProfileAssociations']:
        response = ec2_client.disassociate_iam_instance_profile(
            AssociationId=association['AssociationId']
        )
    
    print("Deassociated IAM role for instance " + instance_id)
    print(str(response))

def isolate_vm_with_sg(ec2, instance_id):
    ec2 = boto3.resource('ec2')
    instance = ec2.Instance(instance_id)

    # Get your public IP
    my_ip = requests.get('https://api.ipify.org').text + '/32'

    # Create a new isolated security group
    sg = ec2.create_security_group(
        GroupName=f'isolate-{instance_id}',
        Description='Temporary isolated SG with SSH only',
        VpcId=instance.vpc_id
    )
    # Allow SSH only from your IP
    sg.authorize_ingress(
        IpPermissions=[{
            'IpProtocol': 'tcp',
            'FromPort': 22,
            'ToPort': 22,
            'IpRanges': [{'CidrIp': my_ip}]
        }]
    )
    # Block all outbound traffic
    sg.revoke_egress(
        IpPermissions=[{'IpProtocol': '-1', 'IpRanges': [{'CidrIp': '0.0.0.0/0'}]}]
    )

    # Add new SG to existing ones
    instance.modify_attribute(Groups=[sg.id])

def create_volume_snapshot(volume_id):
    try:
        ec2_client = boto3.client('ec2')

        response = ec2_client.create_snapshot(
            Description='Snapshot from MCP for investigation',
            VolumeId=volume_id
        )

        logging.info(f"Created snapshot for volume {volume_id}")
        return response['SnapshotId']
    except Exception as e:
        logging.error("Error while creating snapshot", exc_info=True)
        raise