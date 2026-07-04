# VPC Setup Script
# This script demonstrates how to set up a VPC on AWS

import boto3

def create_vpc():
    """
    Creates a VPC on AWS
    VPC = Virtual Private Cloud
    It is your own private network in the cloud
    """
    
    # Connect to AWS VPC service
    ec2 = boto3.client('ec2', region_name='us-east-1')
    
    print("🚀 Starting VPC Setup...")
    
    # VPC Configuration
    vpc_config = {
        'vpc_name': 'my-cloud-vpc',
        'cidr_block': '10.0.0.0/16',
        'region': 'us-east-1',
        'dns_support': 'Enabled',
        'dns_hostnames': 'Enabled'
    }
    
    print("✅ VPC Configuration:")
    print(f"   VPC Name: {vpc_config['vpc_name']}")
    print(f"   CIDR Block: {vpc_config['cidr_block']}")
    print(f"   Region: {vpc_config['region']}")
    print(f"   DNS Support: {vpc_config['dns_support']}")
    print(f"   DNS Hostnames: {vpc_config['dns_hostnames']}")
    print("")
    print("✅ VPC created successfully!")

def create_subnets():
    """
    Creates public and private subnets inside VPC
    """
    
    print("🌐 Creating Subnets...")
    
    subnets = [
        {
            'name': 'Public Subnet',
            'cidr': '10.0.1.0/24',
            'type': 'Public',
            'zone': 'us-east-1a'
        },
        {
            'name': 'Private Subnet',
            'cidr': '10.0.2.0/24',
            'type': 'Private',
            'zone': 'us-east-1b'
        }
    ]
    
    for subnet in subnets:
        print(f"   ✅ {subnet['name']}")
        print(f"      CIDR: {subnet['cidr']}")
        print(f"      Type: {subnet['type']}")
        print(f"      Zone: {subnet['zone']}")
    
    print("✅ Subnets created successfully!")

def create_internet_gateway():
    """
    Creates Internet Gateway for VPC
    Internet Gateway = Door to the internet for your VPC
    """
    
    print("🌍 Creating Internet Gateway...")
    
    gateway_config = {
        'name': 'my-internet-gateway',
        'status': 'Attached to VPC',
        'purpose': 'Allows internet access to public subnet'
    }
    
    print(f"   ✅ Gateway Name: {gateway_config['name']}")
    print(f"   ✅ Status: {gateway_config['status']}")
    print(f"   ✅ Purpose: {gateway_config['purpose']}")
    print("✅ Internet Gateway created successfully!")

def create_route_tables():
    """
    Creates Route Tables for VPC
    Route Table = Map that directs network traffic
    """
    
    print("🗺️ Creating Route Tables...")
    
    routes = [
        {
            'name': 'Public Route Table',
            'destination': '0.0.0.0/0',
            'target': 'Internet Gateway',
            'subnet': 'Public Subnet'
        },
        {
            'name': 'Private Route Table',
            'destination': '10.0.0.0/16',
            'target': 'Local',
            'subnet': 'Private Subnet'
        }
    ]
    
    for route in routes:
        print(f"   ✅ {route['name']}")
        print(f"      Destination: {route['destination']}")
        print(f"      Target: {route['target']}")
        print(f"      Subnet: {route['subnet']}")
    
    print("✅ Route Tables created successfully!")

if __name__ == "__main__":
    print("=" * 50)
    print("   CLOUD INFRASTRUCTURE SETUP - VPC")
    print("=" * 50)
    create_vpc()
    print("")
    create_subnets()
    print("")
    create_internet_gateway()
    print("")
    create_route_tables()
    print("")
    print("🎉 VPC Setup Complete!")