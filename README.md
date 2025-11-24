# Cloud Incident Response MCP

This project provides a set of MCP tools for automated response actions across AWS and GCP environments. It exposes security and containment operations through a FastMCP server.

## Features

### AWS
- **EC2**
  - Isolate an instance by applying network restrictions and detaching roles.
  - Create EBS volume snapshots.
- **VPC**
  - Remove public routes, NAT gateways, and internet gateways.
- **IAM**
  - Block a user.
  - Delete access keys.
  - Reset passwords with forced rotation.
- **S3**
  - Apply private bucket policies.

### GCP
- **Compute**
  - Isolate VMs.
  - Create snapshots for VM disks.
- **Network**
  - Remove external routing and gateways from VPCs.
- **IAM**
  - Delete keys.
  - Reset passwords.
- **Storage**
  - Apply private bucket policies.
