import boto3
import json
import logging


def block_user(username):
    try:
        iam = boto3.client('iam')

        deny_all_policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Deny",
                    "Action": "*",
                    "Resource": "*"
                }
            ]
        }

        # Create the policy
        response = iam.create_policy(
            PolicyName='DenyAllPolicy',
            PolicyDocument=json.dumps(deny_all_policy)
        )

        policy_arn = response['Policy']['Arn']

        # Attach the policy to a user
        iam.attach_user_policy(
            UserName=username,
            PolicyArn=policy_arn
        )

        logging.info(f"Deny-all policy attached to {username}")
    except Exception as e:
        logging.error(f"Error while blocking user")
        logging.error(str(e))

def delete_key(username, key_id):
    try:
        iam = boto3.client('iam')
        iam.delete_access_key(
            UserName=username,
            AccessKeyId = key_id
        )
        
        logging.info(f"IAM Key {key_id} deletion successful")
    except Exception as e:
        logging.error(f"Error while deleting key {key_id}", exc_info=True)
        raise

def reset_password(username, new_pass):
    try:
        iam = boto3.client('iam')
        iam.update_login_profile(
            Password = new_pass,
            UserName = username,
            PasswordResetRequired = True
        )
        logging.info(f"Password change successful for {username}")
    except Exception as e:
        logging.error(f"Error changing password for {username}", exc_info=True)
        raise