# AWS  WAF-Webhook-Protection


## Overview

This project demonstrates how to secure a webhook endpoint using **AWS Web Application Firewall (WAF)**. The solution restricts access based on approved source IP addresses and HTTP request methods.

A Flask-based webhook application is hosted on an Amazon EC2 instance behind an Application Load Balancer (ALB). AWS WAF is associated with the ALB to inspect incoming requests and block unauthorized traffic.

## Objectives

- Restrict webhook access to approved IP addresses.
- Allow only HTTP POST requests to the webhook endpoint.
- Block unauthorized requests using AWS WAF rules.
- Host the webhook application on Amazon EC2.
- Monitor incoming traffic and verify request handling.

## Architecture

![AWS WAF Webhook Protection Architecture](architecture/architecture.png)

### Request Flow

1. Client sends an HTTP request.
2. AWS WAF inspects the incoming request.
3. WAF checks the source IP address and HTTP method.
4. Authorized requests are forwarded to the Application Load Balancer.
5. ALB forwards traffic to the EC2-hosted Flask application.
6. Unauthorized requests are blocked with HTTP 403.

## AWS Services Used

| Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Flask webhook application |
| AWS WAF | Filters and protects incoming requests |
| AWS WAF IP Set | Stores approved source IP addresses |
| Application Load Balancer | Routes incoming requests to EC2 |
| Target Group | Connects ALB to the EC2 instance |
| Security Groups | Controls network-level access |
| Amazon CloudWatch | Intended for WAF log monitoring |

## WAF Configuration

A Regional Web ACL named `WAF-Webhook-POC-ACL` was created and associated with the Application Load Balancer.

### IP Set

An IPv4 IP Set was configured to maintain the approved source IP addresses.

Example:

```text
YOUR_PUBLIC_IP/32
```

### Configured Rules

**Rule 1: Block Unauthorized Webhook IPs**

- Matches the URI path `/webhook/razorpay`.
- Checks whether the source IP is NOT in the approved IP Set.
- Blocks unauthorized requests.

**Rule 2: Block Non-POST Webhook Requests**

- Matches the URI path `/webhook/razorpay`.
- Checks whether the HTTP method is NOT POST.
- Blocks requests using other HTTP methods.

**Default Web ACL Action:** Allow.

## Application Details

A Flask application was deployed on EC2 and configured to listen on port `5000`.

### Available Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Application status |
| `/health` | GET | Health check |
| `/webhook/razorpay` | POST | Simulated webhook endpoint |

### Application Setup

Install the required dependencies:

```bash
pip install -r application/requirements.txt
```

Start the Flask application:

```bash
python application/app.py
```

The application listens on:

```text
0.0.0.0:5000
```

## Testing

The following scenarios are used to validate the WAF configuration.

| Test Scenario | Expected Result |
|---|---|
| Approved IP + POST request | HTTP 200 OK |
| Unauthorized IP + POST request | HTTP 403 Forbidden |
| Approved IP + GET webhook request | HTTP 403 Forbidden |
| Approved IP + GET health request | HTTP 200 OK |

### Sample POST Request

```bash
curl -i -X POST http://YOUR_ALB_DNS/webhook/razorpay \
-H "Content-Type: application/json" \
-d '{"event":"payment.captured","payment_id":"pay_test123"}'
```

### Expected Successful Response

```json
{
  "message": "Webhook received successfully",
  "status": "success"
}
```

## Security Considerations

- EC2 application port `5000` should accept traffic only from the ALB security group.
- SSH access should be restricted to authorized IP addresses.
- Approved IP addresses must be maintained and updated.
- Production deployments should use HTTPS.
- Real webhook integrations must validate provider signatures.
- Webhook signature verification, replay protection, and idempotency are not implemented in this simulation.

## Future Enhancements

- Enable AWS WAF logging using CloudWatch Logs.
- Create reusable AWS WAF Rule Groups.
- Configure CloudWatch alarms for blocked requests.
- Implement rate-based rules to control excessive requests.
- Configure HTTPS using AWS Certificate Manager.
- Integrate actual Razorpay webhook signature verification.

## Project Outcome

Successfully implemented an AWS WAF-based webhook protection POC using EC2, ALB, and Flask.

The configuration demonstrated IP-based access control and HTTP method validation, with successful POST requests from the approved IP returning HTTP 200.


## Disclaimer

This project is created for learning and demonstration purposes. It uses a simulated webhook endpoint and does not process actual Razorpay payments.
