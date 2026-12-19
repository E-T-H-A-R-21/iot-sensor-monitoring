# AWS Cost Analysis

**Project:** IoT Sensor Monitoring Dashboard  
**Course:** CSE363 – Cloud Computing  
**AWS Region:** US East (N. Virginia) – us-east-1

## 1. Introduction

This document provides an estimated monthly cost analysis for the AWS infrastructure used by the IoT Sensor Monitoring Dashboard.

The estimate considers the main AWS resources deployed in the project, including EC2, EBS, public IPv4, EBS snapshots, and S3.

The estimates are based on published On-Demand pricing assumptions and do not represent an actual AWS invoice.

## 2. Infrastructure Cost Assumptions

The project uses:

- One EC2 `t3.micro` instance.
- Two EBS volumes, each provisioned at 8 GB.
- One public IPv4 address.
- One EBS snapshot.
- One S3 bucket containing CSV backup objects.
- No NAT Gateway.
- No additional paid load balancer or managed database service.

The monthly estimate uses 730 hours.

## 3. Estimated Monthly Cost

| AWS Resource | Quantity / Assumption | Estimated Monthly Cost |
|---|---|---:|
| EC2 t3.micro | 730 hours × $0.0104/hour | $7.59 |
| EBS gp3 storage | 16 GB × $0.08/GB-month | $1.28 |
| Public IPv4 address | 730 hours × $0.005/hour | $3.65 |
| EBS snapshot | Upper estimate: 8 GB × $0.05/GB-month | $0.40 |
| S3 storage and requests | Small CSV backup objects | Low / usage-dependent |
| **Estimated Total** | Excluding S3 usage-dependent charges | **$12.92/month** |

### Important Pricing Assumptions

1. The EC2 estimate assumes Linux On-Demand pricing for `t3.micro` in `us-east-1`.
2. The EBS estimate assumes both 8 GB volumes use the gp3 storage type. The root volume type should be verified before treating this amount as exact.
3. The snapshot estimate is an upper planning estimate based on 8 GB of billable snapshot data. EBS snapshots are incremental, and actual charges depend on stored snapshot data rather than simply the provisioned volume size.
4. S3 charges depend on stored object versions, requests, and data transfer. The current project backup objects are small, but S3 cost should not be assumed to be exactly zero.
5. Taxes, data transfer, additional CPU credit charges, and other usage-dependent charges are not included.

## 4. Cost Calculation

### EC2

Hourly rate:

`$0.0104`

Monthly estimate:

`730 × 0.0104 = $7.592`

Rounded:

`$7.59`

### EBS

Assuming two 8 GB gp3 volumes:

`(8 + 8) × 0.08 = $1.28/month`

This estimate assumes baseline gp3 performance without additional provisioned IOPS or throughput.

### Public IPv4

Hourly rate:

`$0.005`

Monthly estimate:

`730 × 0.005 = $3.65`

### EBS Snapshot

Planning estimate:

`8 × 0.05 = $0.40/month`

The actual snapshot charge may be lower or higher depending on the amount of billable stored data and retained snapshots.

### Estimated Total

`7.59 + 1.28 + 3.65 + 0.40 = $12.92/month`

S3 and other usage-dependent charges are excluded from this arithmetic total.

## 5. Potential Hidden Charges

The following items should be monitored:

- Public IPv4 addresses, including Elastic IP addresses.
- EBS volumes that remain allocated after an EC2 instance is stopped.
- EBS snapshots retained after the project is completed.
- S3 object versions and API requests.
- Data transfer charges.
- Additional EC2 CPU credit charges where applicable.
- Any optional paid AWS services.

A stopped EC2 instance does not automatically remove charges for attached EBS storage or retained snapshots.

## 6. Cost Optimization Decisions

The project uses several cost-conscious design decisions:

1. A single `t3.micro` EC2 instance hosts the application services.
2. Docker Compose runs the application components on one host instead of requiring multiple EC2 instances.
3. PostgreSQL uses a separate 8 GB EBS data volume.
4. S3 stores small backup files rather than requiring another storage server.
5. No NAT Gateway was deployed because it is not required by the project architecture.
6. CloudWatch paid features and additional managed services were not introduced.

## 7. AWS Academy Learner Lab Considerations

The project runs in the AWS Academy Learner Lab environment.

The estimated On-Demand prices are useful for comparing resource costs, but they do not represent the actual amount deducted from the team's Learner Lab credits.

The team should monitor the available credit balance in the Learner Lab dashboard.

Billing and Cost Explorer access may be restricted by the lab environment. Therefore, the cost table is an engineering estimate rather than a verified billing report.

## 8. Conclusion

The estimated infrastructure cost is approximately **$12.92 per month**, excluding usage-dependent S3 charges and other possible additional costs.

The estimate assumes continuous operation for 730 hours and the stated resource configuration.

The project uses a small EC2 instance, limited EBS storage, S3 backups, and no NAT Gateway to keep the architecture relatively economical.

Actual costs depend on resource runtime, storage configuration, snapshot retention, public IPv4 usage, and AWS Academy account conditions.

## 9. References

- Amazon EC2 T3 Instance Pricing – AWS
- Amazon EBS Pricing – AWS
- Amazon VPC Public IPv4 Pricing – AWS
- Amazon S3 Pricing – AWS
- AWS Pricing Calculator