import boto3
import logging

def isolate_vpc(vpc_id):
    try:
        ec2 = boto3.client('ec2')

        # --- Remove Internet Gateways ---
        igws = ec2.describe_internet_gateways(
            Filters=[{'Name': 'attachment.vpc-id', 'Values': [vpc_id]}]
        )['InternetGateways']

        for igw in igws:
            igw_id = igw['InternetGatewayId']
            ec2.detach_internet_gateway(InternetGatewayId=igw_id, VpcId=vpc_id)
            ec2.delete_internet_gateway(InternetGatewayId=igw_id)
            print(f"Detached and deleted IGW: {igw_id}")

        # --- Remove NAT Gateways ---
        nat_gateways = ec2.describe_nat_gateways(
            Filter=[{'Name': 'vpc-id', 'Values': [vpc_id]}]
        )['NatGateways']

        for nat in nat_gateways:
            nat_id = nat['NatGatewayId']
            ec2.delete_nat_gateway(NatGatewayId=nat_id)
            print(f"Deleted NAT Gateway: {nat_id}")

        # --- Remove public routes (0.0.0.0/0, ::/0) ---
        rts = ec2.describe_route_tables(
            Filters=[{'Name': 'vpc-id', 'Values': [vpc_id]}]
        )['RouteTables']

        for rt in rts:
            rt_id = rt['RouteTableId']
            for route in rt.get('Routes', []):
                cidr = route.get('DestinationCidrBlock') or route.get('DestinationIpv6CidrBlock')
                if cidr in ['0.0.0.0/0', '::/0']:
                    try:
                        if 'DestinationCidrBlock' in route:
                            ec2.delete_route(RouteTableId=rt_id, DestinationCidrBlock='0.0.0.0/0')
                        else:
                            ec2.delete_route(RouteTableId=rt_id, DestinationIpv6CidrBlock='::/0')
                        print(f"Removed public route from {rt_id}")
                    except Exception as e:
                        print(f"Skipping route in {rt_id}: {e}")

        logging.info(f"VPC {vpc_id} is now fully isolated.")
    except Exception as e:
        logging.error(f"Error while isolating {vpc_id}", exc_info=True)
        raise