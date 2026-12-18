# Cloud Cost Estimation

## Overview

This document compares two possible deployment options for the Customer Churn API:

1. Azure Kubernetes Service (AKS)
2. Azure Container Apps with Scale to Zero

The Lab 5 implementation was deployed locally using Minikube. Azure costs below are conceptual estimates, not actual charges.

## 1. Azure Kubernetes Service (AKS)

AKS is suitable for applications that require Kubernetes orchestration and more control over deployment.

Potential cost components:

- Kubernetes cluster management fees, depending on the selected tier.
- Virtual machine nodes running the application Pods.
- Managed disks and persistent storage.
- Load balancer and networking resources.
- Container registry storage.
- Monitoring and log retention.
- Outbound network traffic.

### Cost considerations

The application uses two replicas as a baseline and can scale up to six replicas through HPA.

AKS nodes may continue running even when application traffic is low. Therefore, compute costs can continue even when the API receives no requests.

## 2. Azure Container Apps with Scale to Zero

Azure Container Apps provides a managed container platform without requiring direct management of Kubernetes nodes.

Potential cost components:

- vCPU and memory consumption.
- Requests handled by the application.
- Container registry storage.
- Logging and monitoring.
- Outbound network traffic.

### Cost considerations

Container Apps supports scaling down to zero replicas when configured appropriately.

This can reduce compute costs during periods with no incoming requests. However, storage, logging, networking, and other resources may still incur charges.

## 3. Comparison

| Category | AKS | Azure Container Apps |
|---|---|---|
| Infrastructure management | More control and responsibility | Managed platform |
| Kubernetes access | Full Kubernetes environment | Abstracted from the user |
| Scaling | HPA and cluster autoscaling | Automatic scaling rules |
| Scale to zero | Not typical for a continuously running node pool | Supported |
| Low-traffic cost | Nodes may continue running | Can reduce compute usage to zero |
| Operational complexity | Higher | Lower |
| Best suited for | Complex Kubernetes workloads | Simpler containerized applications |

## 4. Cost Estimation Assumptions

No exact monthly price is reported because the deployment was not provisioned in Azure.

Actual costs depend on:

- Azure region.
- CPU and memory allocation.
- Number of replicas and running hours.
- Incoming request volume.
- Storage and logging retention.
- Network traffic.
- Selected service tier.

A practical monthly estimate should be calculated using the official Azure Pricing Calculator:

https://azure.microsoft.com/pricing/calculator/

## 5. Conclusion

For this Lab 5 project, AKS provides greater Kubernetes control and supports the demonstrated deployment, monitoring, and autoscaling configuration.

Azure Container Apps may be more cost-efficient for workloads with intermittent traffic because it supports Scale to Zero.

Since the lab was completed locally using Minikube, no Azure infrastructure charges were incurred for this implementation.
