# Step 105. Terraform

Declarative IaC tool with plan/apply workflow and provider ecosystem for AWS, GCP, Azure, Kubernetes.

## Why it matters

- Operators and backend engineers encounter **terraform** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```hcl
resource "aws_s3_bucket" "logs" {
  bucket = "${var.env}-app-logs"
}
```

## Key point

Remote state with locking; separate state per environment.

## Tip

Use `terraform plan` in PR checks before apply.

---

[← Prev](104-infrastructure-as-code.md) | [Index](index.md) | [Next →](106-helm-charts.md)
