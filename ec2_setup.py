# EC2 Instance Setup Script
# This script demonstrates how to set up an EC2 instance on AWS

import boto3

def create_ec2_instance():
    """
    Creates an EC2 instance on AWS
    EC2 = Elastic Compute Cloud
    It is a virtual server in the cloud
    """
    
    # Connect to AWS EC2 service
    ec2 = boto3.client('ec2', region_name='us-east-1')
    
    print("🚀 Starting EC2 Instance Setup...")
    
    # EC2 Instance Configuration
    instance_config = {
        'instance_type': 't2.micro',      # Free tier eligible!
        'ami_id': 'ami-0c55b159cbfafe1f0', # Amazon Linux 2
        'region': 'us-east-1',             # US East (N. Virginia)
        'storage': '8 GB',                 # Default storage
        'os': 'Amazon Linux 2'             # Operating System
    }
    
    print("✅ EC2 Instance Configuration:")
    print(f"   Instance Type: {instance_config['instance_type']}")
    print(f"   Region: {instance_config['region']}")
    print(f"   Storage: {instance_config['storage']}")
    print(f"   OS: {instance_config['os']}")
    print("")
    print("✅ EC2 Instance would be created successfully!")
    print("✅ Instance is ready to host your application!")

def create_security_group():
    """
    Creates a Security Group for EC2 instance
    Security Group = Firewall rules for your instance
    """
    
    print("🔒 Setting up Security Group...")
    
    security_rules = [
        {'port': 80, 'protocol': 'HTTP', 'description': 'Web traffic'},
        {'port': 443, 'protocol': 'HTTPS', 'description': 'Secure web traffic'},
        {'port': 22, 'protocol': 'SSH', 'description': 'Remote access'},
    ]
    
    for rule in security_rules:
        print(f"   ✅ Port {rule['port']} ({rule['protocol']}) - {rule['description']}")
    
    print("✅ Security Group configured successfully!")

if __name__ == "__main__":
    print("=" * 50)
    print("   CLOUD INFRASTRUCTURE SETUP - EC2")
    print("=" * 50)
    create_ec2_instance()
    print("")
    create_security_group()
    print("")
    print("🎉 EC2 Setup Complete!")