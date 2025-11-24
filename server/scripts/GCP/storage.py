from google.cloud import storage
import logging

def set_bucket_private(bucket_name):
    try:
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        bucket.iam_configuration.uniform_bucket_level_access_enabled = True
        bucket.patch()
        policy = bucket.get_iam_policy(requested_policy_version=3)
        policy.bindings = [b for b in policy.bindings if b['role'] != 'roles/storage.objectViewer']
        bucket.set_iam_policy(policy)
        logging.info(f"Bucket {bucket_name} set to private")
    except Exception as e:
        logging.error("Error while setting bucket as private", exc_info=True)
        raise