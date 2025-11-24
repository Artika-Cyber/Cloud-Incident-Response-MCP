import boto3
import logging

def set_bucket_private(bucket_name):
    try:
        s3_client = boto3.client('s3')   

        s3_client.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                'BlockPublicAcls': True,
                'IgnorePublicAcls': True,
                'BlockPublicPolicy': True,
                'RestrictPublicBuckets': False
            }
        )

        logging.info(f"Bucket {bucket_name} is now private")
    except Exception as e:
        logging.error(f"Error setting {bucket_name} to private", exc_info=True)
        raise