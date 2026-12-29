# Infrastructure

Core stack in AWS CDK or Terraform (increment 4.6). Expected pieces, per the reference architecture:
API Gateway, AgentCore Runtime/Memory/Gateway, Step Functions (end-of-day batch), EventBridge, SQS + DLQ,
Lambda tools, Bedrock Knowledge Base, Bedrock Guardrails, IAM (one scoped role per tool), KMS,
Secrets Manager, CloudWatch alarms. Sprint 1: budgets and cost alarms.
