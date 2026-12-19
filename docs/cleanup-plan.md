# AWS Cleanup and Resource Retention Plan

**Project:** IoT Sensor Monitoring Dashboard  
**Course:** CSE363 – Cloud Computing  
**AWS Region:** us-east-1

## 1. Purpose

This document defines a safe cleanup plan for the AWS resources used by the IoT Sensor Monitoring Dashboard.

The purpose is to prevent unnecessary resource usage and potential charges after the final demonstration and project submission.

**Important:** This document describes planned cleanup actions only. No AWS resources are deleted as part of this documentation.

## 2. Current AWS Resources

The project uses the following resources:

| Resource | Purpose | Cleanup Consideration |
|---|---|---|
| EC2 instance | Hosts the Docker Compose application | Stop or terminate after final approval |
| Root EBS volume | Stores the operating system and application environment | Check deletion policy before termination |
| Data EBS volume | Stores persistent PostgreSQL data | Retain until backup and submission verification |
| EBS snapshot | Recovery point for database storage | Retain until recovery evidence is secured |
| S3 bucket | Stores CSV backups and object versions | Retain until backup evidence is secured |
| Elastic IP | Provides a stable public endpoint | Disassociate and release when no longer needed |
| Security Group | Controls network access | Delete only after dependent resources are removed |
| VPC and subnets | Provide network infrastructure | Delete only after all dependent resources are removed |

## 3. Before Cleanup: Required Checks

The team must complete the following checks before deleting resources:

- Confirm that the final project has been submitted.
- Confirm that the instructor no longer needs the live AWS endpoint.
- Ensure the source code is pushed to the Git repository.
- Save the final architecture diagram and screenshots.
- Save the test results and representative application logs.
- Verify that the database backup exists in S3.
- Verify that the EBS snapshot is completed.
- Confirm that the backup and restore evidence is available.
- Record the final AWS resource IDs and configuration.

## 4. Planned Cleanup Procedure

### Step 1 – Preserve Project Evidence

Keep the following items:

- Git repository and source code.
- Dockerfiles and Compose configuration.
- AWS audit script.
- Architecture diagram.
- Test evidence.
- Cost analysis.
- Backup and recovery evidence.
- Final technical report.

### Step 2 – Review EC2 Configuration

Before terminating EC2:

- Confirm the final demonstration is complete.
- Record the instance ID and final configuration.
- Check the root EBS volume's DeleteOnTermination setting.
- Confirm whether the root volume must be retained.
- Verify that the data volume is not accidentally deleted.

### Step 3 – Handle Elastic IP

If the Elastic IP is no longer required and its use was authorized:

1. Disassociate it from the EC2 instance.
2. Release the Elastic IP allocation.
3. Verify that the address is no longer allocated.

This prevents unnecessary public IPv4 address charges.

### Step 4 – Handle EC2 and EBS

After confirming that the application is no longer required:

1. Stop or terminate the EC2 instance according to the team's approved cleanup decision.
2. Review the root volume deletion behavior.
3. Retain the separate data EBS volume until its backup has been verified.
4. Retain the EBS snapshot until the recovery evidence is safely stored.
5. Delete unused EBS volumes only after confirming that their data is no longer needed.

Stopping EC2 does not automatically remove charges for EBS volumes or snapshots.

### Step 5 – Handle S3

Before deleting the S3 bucket:

1. Verify that all required backup objects have been retained elsewhere if necessary.
2. Review object versions.
3. Review delete markers.
4. Remove all object versions and delete markers only when the team has approved permanent deletion.
5. Delete the bucket only after it is empty.

S3 versioning means deleting the current object does not necessarily remove its previous versions.

### Step 6 – Handle Networking Resources

After compute resources and other dependencies have been removed:

1. Review Security Group dependencies.
2. Remove unused Security Groups only when they are no longer associated with resources.
3. Review subnet dependencies.
4. Remove route tables and routes when no longer needed.
5. Detach and delete the Internet Gateway when appropriate.
6. Delete the subnets.
7. Delete the custom VPC after all dependent resources have been removed.

Networking resources must not be deleted while active resources still depend on them.

## 5. AWS Academy Learner Lab Considerations

The project uses AWS Academy Learner Lab.

The lab session may end after its allowed duration, and EC2 instances may be stopped automatically.

However, EBS and S3 data can persist after the session ends.

Therefore:

- Do not assume that ending a lab session deletes all resources.
- Check the EC2 instance state after each session.
- Retain required EBS and S3 evidence.
- Check available Learner Lab credits.
- Avoid creating additional paid resources without instructor authorization.

## 6. Final Cleanup Verification Checklist

| Item | Expected Final State |
|---|---|
| EC2 instance | Stopped or terminated according to the approved plan |
| Elastic IP | Released if no longer required |
| Root EBS volume | Deleted or retained according to the verified policy |
| Data EBS volume | Retained until data is safely backed up |
| EBS snapshot | Retained until recovery evidence is secured |
| S3 backups | Retained until final verification |
| S3 versions | Reviewed before permanent deletion |
| Security Groups | No unnecessary dependent resources |
| VPC and subnets | Removed only after all dependencies are cleared |
| Git repository | Source code and documentation preserved |

## 7. Safety Rules

- Never delete the only remaining copy of important project data.
- Never delete the EBS data volume before verifying the backup.
- Never delete the final recovery snapshot before confirming that it is no longer needed.
- Never delete S3 versions before securing required evidence.
- Never remove networking resources while active resources depend on them.
- Never perform cleanup before the final demonstration and submission are complete.

## 8. Conclusion

This cleanup plan provides a controlled approach to reducing unnecessary AWS resource usage after project completion.

It prioritizes evidence preservation, database recovery, backup retention, and safe removal of unused resources.

All cleanup operations require final team approval and must follow AWS Academy Learner Lab restrictions.