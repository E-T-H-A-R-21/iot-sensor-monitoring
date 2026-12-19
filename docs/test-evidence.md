# Test Evidence – IoT Sensor Monitoring Dashboard

## 1. Purpose

This document records the testing activities performed for the IoT Sensor Monitoring Dashboard cloud deployment.

The tests cover application reachability, Docker service communication, persistent storage, backup protection, recovery, security controls, AWS CLI automation, and failure handling.

**Test period:** December 2026  
**AWS Region:** us-east-1  
**Environment:** AWS Academy Learner Lab, Ubuntu EC2 instance, Docker Compose.

---

## 2. Test Summary

| Test ID | Requirement | Test Area | Result |
|---|---|---|---|
| T1 | R1 | Dashboard Reachability | PASS |
| T2 | R1 / R6 | Container Cooperation | PASS |
| T3 | R4 / R6 | Data Persistence | PASS |
| T4 | R5 | S3 Backup Protection | PASS |
| T5 | R4 | Snapshot Restore | PASS |
| T6 | R2 / R3 | Network and IAM Security | PASS |
| T7 | R7 | AWS CLI Automation | PASS |
| T8 | R8 | Failure and Recovery | PASS |

---

## 3. Detailed Test Results

### T1 – Dashboard Reachability

**Objective:** Verify that users can access the dashboard and view sensor readings.

**Test procedure:**
1. Open the EC2 public endpoint in a browser.
2. Verify that the Sensor Monitoring dashboard loads.
3. Verify that Sensor Readings are displayed.
4. Check the application health endpoint.
5. Observe whether new readings appear over time.

**Expected result:**
- Dashboard returns HTTP 200.
- API health endpoint returns HTTP 200.
- Sensor readings are displayed and updated.

**Actual result:**
- Dashboard was accessible through the public endpoint.
- API health endpoint returned HTTP 200.
- The API returned a healthy status.
- Reading count increased from 1828 to 1844 during a 60-second observation.

**Status:** PASS

**Evidence references:**
- T1-dashboard-browser
- T1-dashboard-http-200
- T1-api-health-200
- T1-reading-count

---

### T2 – Container Cooperation

**Objective:** Verify communication between the simulator, backend, and database.

**Test procedure:**
1. Inspect Docker Compose service status.
2. Review simulator logs.
3. Review backend logs.
4. Verify that readings are inserted into PostgreSQL.

**Expected result:**
- All required services operate correctly.
- Simulator sends readings to the backend.
- Backend processes requests and stores readings in PostgreSQL.

**Actual result:**
- Simulator generated sensor readings and successfully sent them.
- Backend returned HTTP 201 for reading creation requests.
- Backend returned HTTP 200 for health, recent readings, and statistics requests.
- PostgreSQL was healthy and contained newly inserted readings.

**Status:** PASS

**Evidence references:**
- T2-docker-ps
- T2-simulator-logs
- T2-backend-logs
- T2-postgres-records

---

### T3 – EBS Data Persistence

**Objective:** Verify that PostgreSQL data survives container recreation and EC2 reboot.

**Test procedure:**
1. Verify the EBS volume mount.
2. Verify the PostgreSQL data directory.
3. Record the number of database rows.
4. Recreate the application containers.
5. Verify that the records remain available.
6. Reboot EC2 and verify the database again.

**Expected result:**
- PostgreSQL data remains available after container recreation.
- EBS remounts after reboot.
- Existing database records are preserved.

**Actual result:**
- Separate EBS volume was mounted at `/mnt/iot-data`.
- PostgreSQL used the persistent host directory `/mnt/iot-data/postgres`.
- Records remained available after container recreation.
- Database records were still present after EC2 reboot.

**Status:** PASS

**Evidence references:**
- T3-ebs-mount
- T3-docker-volume
- T3-before-container-recreation
- T3-after-container-recreation
- T3-after-ec2-reboot

---

### T4 – S3 Backup Protection

**Objective:** Verify backup storage security, versioning, and recovery access.

**Test procedure:**
1. Verify that S3 bucket versioning is enabled.
2. Verify Block Public Access settings.
3. Inspect the uploaded backup object.
4. Retrieve an older object version.
5. Generate and test a presigned URL.

**Expected result:**
- Versioning is enabled.
- Public access is blocked.
- Backup object is stored successfully.
- Older versions can be retrieved.
- Presigned URL provides temporary access.

**Actual result:**
- S3 versioning was enabled.
- All Block Public Access settings were enabled.
- Backup object was stored with AES256 encryption.
- Two object versions were available.
- An older version was successfully retrieved.
- Presigned URL returned HTTP 200.

**Status:** PASS

**Evidence references:**
- T4-s3-versioning
- T4-block-public-access
- T4-backup-object
- T4-old-version-restore
- T4-presigned-url

---

### T5 – EBS Snapshot Restore

**Objective:** Verify that an EBS snapshot can be used to recover database data.

**Test procedure:**
1. Create an EBS snapshot.
2. Wait until snapshot status becomes completed.
3. Create a temporary volume from the snapshot.
4. Attach and mount the temporary volume.
5. Start an isolated PostgreSQL restore test.
6. Query the restored database.
7. Remove temporary test resources.

**Expected result:**
- Snapshot completes successfully.
- Restored volume contains database data.
- PostgreSQL can start using the restored data.
- Database records can be queried.

**Actual result:**
- Snapshot completed successfully.
- Temporary volume was created from the snapshot.
- PostgreSQL started in an isolated restore-test container.
- SQL query returned 122 records.
- Temporary test resources were cleaned up.
- Original snapshot and production data volume were retained.

**Status:** PASS

**Evidence references:**
- T5-snapshot-completed
- T5-temporary-volume
- T5-restore-container
- T5-sql-query
- T5-test-cleanup

---

### T6 – Network and IAM Security

**Objective:** Verify that only required application access is publicly available and that IAM permissions follow the Learner Lab restrictions.

**Test procedure:**
1. Check external access to the application port.
2. Check external access to the database port.
3. Check external access to the backend port.
4. Inspect the EC2 IAM role.
5. Execute an allowed AWS read operation.
6. Attempt a restricted IAM operation.

**Expected result:**
- HTTP access is allowed through port 80.
- PostgreSQL port 5432 is not publicly accessible.
- Backend port 8000 is not publicly accessible.
- The EC2 instance uses its assigned IAM role.
- Allowed IAM operations succeed.
- Restricted IAM operations are denied.

**Actual result:**
- Port 80 was reachable.
- Ports 5432 and 8000 were not reachable externally.
- EC2 used the pre-provisioned LabRole.
- `ec2:DescribeInstances` succeeded.
- `iam:CreateUser` was denied by the Learner Lab permission restrictions.

**Status:** PASS

**Evidence references:**
- T6-port-80
- T6-port-5432
- T6-port-8000
- T6-iam-role
- T6-allowed-operation
- T6-denied-operation

---

### T7 – AWS CLI Automation

**Objective:** Verify that the reusable AWS audit script can inspect important cloud resources.

**Test procedure:**
1. Verify script permissions.
2. Check shell syntax.
3. Execute `scripts/aws-audit.sh`.
4. Inspect the reported AWS resource information.

**Expected result:**
- Script is executable.
- Shell syntax is valid.
- Script successfully retrieves the required resource information.

**Actual result:**
- Script executable permission was confirmed.
- `bash -n` returned PASS.
- Script successfully retrieved:
  - AWS caller identity.
  - EC2 instance information.
  - EBS volume information.
  - Snapshot status.
  - S3 versioning status.
  - Backup object metadata.
- Script printed `AUDIT COMPLETED SUCCESSFULLY`.

**Status:** PASS

**Evidence references:**
- T7-script-permissions
- T7-script-syntax
- T7-audit-output

---

### T8 – Failure and Recovery

**Objective:** Verify that the application can recover from a backend failure and that services restart after an EC2 reboot.

**Test procedure:**
1. Check the application health endpoint.
2. Stop the backend container.
3. Verify that the API becomes unavailable.
4. Restart the backend service.
5. Verify API health and public dashboard access.
6. Reboot EC2 and inspect Docker services.

**Expected result:**
- Backend failure is detectable.
- Backend can be restarted successfully.
- API and dashboard become available again.
- Containers configured with restart policies return after EC2 reboot.

**Actual result:**
- Backend was stopped intentionally.
- API requests failed while the backend was unavailable.
- Backend was restarted using Docker Compose.
- API health endpoint returned HTTP 200.
- Public dashboard endpoint returned HTTP 200.
- All four application containers returned after EC2 reboot.

**Status:** PASS

**Evidence references:**
- T8-before-failure
- T8-backend-stopped
- T8-backend-restarted
- T8-api-health
- T8-public-endpoint
- T8-after-ec2-reboot

---

## 4. Overall Results

All eight recorded test scenarios completed successfully.

The tests demonstrated:

- Public dashboard availability.
- Communication between Docker services.
- Persistent database storage using EBS.
- Protected and versioned backups in S3.
- Successful EBS snapshot restoration.
- Network isolation of internal services.
- IAM permission enforcement.
- Reusable AWS CLI auditing.
- Application recovery after backend failure and EC2 reboot.

## 5. Evidence Collection Notes

The evidence references in this document identify the corresponding terminal outputs, browser observations, and test results.

For the final submission, supporting screenshots and command outputs should be stored in `docs/images/` or another clearly organized evidence directory.

This document records observed test results. It does not claim that screenshots are included unless they have actually been collected and saved.