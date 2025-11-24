from mcp.server.fastmcp import FastMCP
import scripts.AWS as aws
import scripts.GCP as gcp

# Initialize server
mcp = FastMCP("cloudresponse")

####### AWS #######
### EC2 VM ###
@mcp.tool()
async def isolate_vm(instance_id: str) -> str:
    """
    Isolate EC2 VM with network restrictions and role detach
    """
    try:
        aws.ec2.isolate_vm(instance_id)
        return f"Successfully isolated {instance_id}"
    except Exception as e:
        return f"Error while isolating {instance_id}"

@mcp.tool()
async def create_volume_snapshot(volume_id: str) -> str:
    """ Creates a snashot for a volume """
    try:
        snapshot_id = aws.ec2.create_volume_snapshot(volume_id)
        return f"Successfully created snapshot for {volume_id}: {snapshot_id}"
    except Exception as e:
        return f"Error while creating snapshot for {volume_id}"

### VPC ###
@mcp.tool()
async def isolate_vpc(vpc_id: str) -> str:
    """
    Isolate VPC (remove public routes, NAT and Internet Gateways)
    """
    try:
        aws.vpc.isolate_vpc(vpc_id)
        return f"Successfully isolated {vpc_id}"
    except Exception as e:
        return f"Error while isolating {vpc_id}"

### IAM ###
@mcp.tool()
async def block_user(username: str) -> str:
    """ Block all actions from a specific user """
    try:
        aws.iam.block_user(username)
        return f"Successfully blocked user {username}"
    except Exception as e:
        return f"Error while blocking user {username}"
    

@mcp.tool()
async def delete_key(username: str, key_id: str) -> str:
    """ Delete an IAM key """
    try:
        aws.iam.delete_key(username, key_id)
        return f"Successfully deleted key {key_id}"
    except Exception as e:
        return f"Error while deleting key {key_id}"
    
@mcp.tool()
async def reset_password(username: str, new_pass: str) -> str:
    """ Reset a user password and forces to change next login """
    try:
        aws.iam.reset_password(username, new_pass)
        return f"Successfully changed password for {username}"
    except Exception as e:
        return f"Error while changing password for user {username}"

### S3 ###
@mcp.tool()
async def set_bucket_private(bucket_name: str) -> str:
    """ Applies a policy to set the bucket as private """
    try:
        aws.s3.set_bucket_private(bucket_name)
        return f"Successfully set bucket {bucket_name} as private"
    except Exception as e:
        return f"Error while setting bucket as private {bucket_name}"


####### GCP #######
### Compute VM ###
@mcp.tool()
async def isolate_vm(vm_name: str) -> str:
    """
    Isolate EC2 VM with network restrictions and role detach
    """
    try:
        gcp.compute.isolate_vm(vm_name)
        return f"Successfully isolated {vm_name}"
    except Exception as e:
        return f"Error while isolating {vm_name}"

@mcp.tool()
async def create_volume_snapshot(project_id: str, zone: str, vm_name: str) -> str:
    """ Creates a snapshot for a volume """
    try:
        snapshot_id = gcp.compute.snapshot_vm(project_id, zone, vm_name)
        return f"Successfully created snapshot for {vm_name}: {snapshot_id}"
    except Exception as e:
        return f"Error while creating snapshot for {vm_name}"

### Network ###
@mcp.tool()
async def isolate_vpc(project_id: str, vpc_name: str) -> str:
    """
    Isolate VPC (remove public routes, NAT and Internet Gateways)
    """
    try:
        gcp.network.isolate_vpc(project_id, vpc_name)
        return f"Successfully isolated {vpc_name}"
    except Exception as e:
        return f"Error while isolating {vpc_name}"

### IAM ###
#@mcp.tool()
#async def block_user(username: str) -> str:
##    """ Block all actions from a specific user """
#    try:
#        gcp.iam.(username)
#        return f"Successfully blocked user {username}"
#    except Exception as e:
#        return f"Error while blocking user {username}"
    

@mcp.tool()
async def delete_key(username: str, key_id: str) -> str:
    """ Delete an IAM key """
    try:
        gcp.iam.delete_iam_key(username, key_id)
        return f"Successfully deleted key {key_id}"
    except Exception as e:
        return f"Error while deleting key {key_id}"
    
@mcp.tool()
async def reset_password(username: str, new_pass: str) -> str:
    """ Reset a user password and forces to change next login """
    try:
        gcp.iam.change_user_password(username, new_pass)
        return f"Successfully changed password for {username}"
    except Exception as e:
        return f"Error while changing password for user {username}"

### Storage ###
@mcp.tool()
async def set_bucket_private(bucket_name: str) -> str:
    """ Applies a policy to set the bucket as private """
    try:
        gcp.storage.set_bucket_private(bucket_name)
        return f"Successfully set bucket {bucket_name} as private"
    except Exception as e:
        return f"Error while setting bucket as private {bucket_name}"

if __name__ == "__main__":
    mcp.run()