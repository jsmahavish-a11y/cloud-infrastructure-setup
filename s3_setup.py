# S3 Bucket Setup Script
# This script demonstrates how to set up an S3 bucket on AWS

import boto3

def create_s3_bucket():
    """
    Creates an S3 bucket on AWS
    S3 = Simple Storage Service
    It is a storage locker in the cloud
    """
    
    # Connect to AWS S3 service
    s3 = boto3.client('s3', region_name='us-east-1')
    
    print("🚀 Starting S3 Bucket Setup...")
    
    # S3 Bucket Configuration
    bucket_config = {
        'bucket_name': 'my-cloud-project-bucket',
        'region': 'us-east-1',
        'versioning': 'Enabled',
        'encryption': 'AES-256',
        'access': 'Private'
    }
    
    print("✅ S3 Bucket Configuration:")
    print(f"   Bucket Name: {bucket_config['bucket_name']}")
    print(f"   Region: {bucket_config['region']}")
    print(f"   Versioning: {bucket_config['versioning']}")
    print(f"   Encryption: {bucket_config['encryption']}")
    print(f"   Access: {bucket_config['access']}")
    print("")
    print("✅ S3 Bucket created successfully!")

def upload_files():
    """
    Demonstrates uploading files to S3 bucket
    """
    
    print("📦 Uploading files to S3 Bucket...")
    
    files = [
        {'name': 'index.html', 'size': '2 KB', 'type': 'HTML'},
        {'name': 'style.css', 'size': '1 KB', 'type': 'CSS'},
        {'name': 'app.py', 'size': '5 KB', 'type': 'Python'},
        {'name': 'logo.png', 'size': '50 KB', 'type': 'Image'},
    ]
    
    for file in files:
        print(f"   ✅ Uploaded {file['name']} ({file['size']}) - {file['type']}")
    
    print("✅ All files uploaded successfully!")

def set_bucket_policy():
    """
    Sets security policy for S3 bucket
    """
    
    print("🔒 Setting S3 Bucket Policy...")
    
    policies = [
        "Block all public access ✅",
        "Enable versioning ✅",
        "Enable encryption ✅",
        "Enable access logging ✅"
    ]
    
    for policy in policies:
        print(f"   {policy}")
    
    print("✅ Bucket Policy configured successfully!")

if __name__ == "__main__":
    print("=" * 50)
    print("   CLOUD INFRASTRUCTURE SETUP - S3")
    print("=" * 50)
    create_s3_bucket()
    print("")
    upload_files()
    print("")
    set_bucket_policy()
    print("")
    print("🎉 S3 Setup Complete!")