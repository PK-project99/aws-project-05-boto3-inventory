import  boto3
import json
from datetime import datetime


def get_ec2_instances():
    ec2=boto3.client("ec2", region_name="ap-south-1")
    response=ec2.describe_instances()
    

    instances=[]
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            instances.append({
                "InstanceId":instance["InstanceId"],
                "InstanceType":instance["InstanceType"],
                "State":instance["State"]["Name"],
                "Region":instance["Placement"]["AvailabilityZone"][:-1],
                "AvailabilityZone":instance["Placement"]["AvailabilityZone"]


            })

    return instances


def get_s3_buckets():
    s3=boto3.client("s3")

    response = s3.list_buckets()
    

    buckets = []

    for bucket in response["Buckets"]:
        buckets.append({
            "Name":bucket["Name"],
            "CreationDate":bucket["CreationDate"].strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return buckets

def save_inventory(instances, buckets):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    identity = boto3.client("sts").get_caller_identity()

    with open("inventory.txt", "w") as f:

        f.write(f"""AWS Infrastructure Inventory
Generated: {timestamp}
Account: {identity["Arn"].split("/")[-1]}
{"="*50}            
                """)
        
        f.write(f"""
EC2 INSTANCES ({len(instances)} found)
{"-"*30}""")
        
        if instances:
            for i in instances:
                f.write(f"""
{"ID":<20}: {i["InstanceId"]}
{"Type":<20}: {i["InstanceType"]}
{"State":<20}: {i["State"]}
{"Region":<20}: {i["Region"]}
{"AvailabilityZone":<20}: {i["AvailabilityZone"]}
                                            
                                             
""")
                
        else:
            f.write("No instances found\n")



        f.write(f"""
S3 BUCKETS {len(buckets)} found
{"-"*30}""")

        if buckets:
            for b in buckets:
                f.write(f"""
{"Name":<20}: {b["Name"]}
{"Created":<20}: {b["CreationDate"]}

""")
        else:
            f.write("No buckets found\n")



print("\n\nFetching EC2 instances.....")
instances = get_ec2_instances()
print(instances)


print("\n\nFetching S3 buckets.....")
buckets=get_s3_buckets()
print(buckets)


print("Saving inventory...")
save_inventory(instances, buckets)

print(f"""
Done! Found {len(instances)} EC2 instances and {len(buckets)} S3 buckets.
Results saved to inventory.txt
""")