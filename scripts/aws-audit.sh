#!/usr/bin/env bash

set -Eeuo pipefail

# AWS configuration
AWS_REGION="${AWS_REGION:-us-east-1}"
INSTANCE_ID="i-0e7c294f39a558d84"
VOLUME_ID="vol-00fccaaca6f318d3f"
SNAPSHOT_ID="snap-07b90256988e961bb"
S3_BUCKET="iot-monitoring-backups-351834093165-20261219"
S3_KEY="backups/sensor-readings-backup.csv"

echo "======================================"
echo " IoT Monitoring - AWS Resource Audit"
echo " Region: $AWS_REGION"
echo "======================================"

echo
echo "===== 1. AWS IDENTITY (STS) ====="
aws sts get-caller-identity \
  --query '{Account:Account,Arn:Arn}' \
  --output table \
  --region "$AWS_REGION"

echo
echo "===== 2. EC2 INSTANCE ====="
aws ec2 describe-instances \
  --instance-ids "$INSTANCE_ID" \
  --region "$AWS_REGION" \
  --query 'Reservations[0].Instances[0].[InstanceId,State.Name,InstanceType,Placement.AvailabilityZone]' \
  --output table

echo
echo "===== 3. EBS VOLUME ====="
aws ec2 describe-volumes \
  --volume-ids "$VOLUME_ID" \
  --region "$AWS_REGION" \
  --query 'Volumes[0].[VolumeId,State,Size,VolumeType,AvailabilityZone]' \
  --output table

echo
echo "===== 4. EBS SNAPSHOT ====="
aws ec2 describe-snapshots \
  --snapshot-ids "$SNAPSHOT_ID" \
  --region "$AWS_REGION" \
  --query 'Snapshots[0].[SnapshotId,State,VolumeSize,StartTime]' \
  --output table

echo
echo "===== 5. S3 BUCKET VERSIONING ====="
aws s3api get-bucket-versioning \
  --bucket "$S3_BUCKET" \
  --region "$AWS_REGION" \
  --output table

echo
echo "===== 6. S3 BACKUP OBJECT ====="
aws s3api head-object \
  --bucket "$S3_BUCKET" \
  --key "$S3_KEY" \
  --region "$AWS_REGION" \
  --query '{Size:ContentLength,Encryption:ServerSideEncryption,VersionId:VersionId,LastModified:LastModified}' \
  --output table

echo
echo "===== AUDIT COMPLETED SUCCESSFULLY ====="
