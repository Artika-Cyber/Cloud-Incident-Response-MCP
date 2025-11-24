from google.cloud import iam_admin_v1

import logging

def delete_iam_key(service_account_email, key_id):
    try:
        client = iam_admin_v1.IAMClient()
        key_name = f"projects/-/serviceAccounts/{service_account_email}/keys/{key_id}"
        client.delete_service_account_key(name=key_name)
        logging.info(f"IAM key {key_id} deleted for {service_account_email}")
    except Exception as e:
        logging.error(f"Error while deleting key", exc_info=True)
        raise