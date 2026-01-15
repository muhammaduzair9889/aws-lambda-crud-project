# AWS Lambda CRUD Project - Setup Guide

## Prerequisites
- AWS account
- IAM role with:
  - Full DynamoDB access
  - Full CloudWatch Events access
- Python 3.x

## Steps to Setup

1. **Create DynamoDB Table**
   - Table name: `learner`
   - Partition key: `learner_id` (String)
   - No sort key needed

2. **Create IAM Role**
   - Name: `lambda-to-access-dynamodb`
   - Attach policies:
     - DynamoDB Full Access
     - CloudWatch Events Full Access

3. **Create Lambda Functions**
   - Go to AWS Lambda → Create function
   - Runtime: Python 3.x
   - Assign the IAM role above
   - Copy each `.py` file from `lambda_functions/` into Lambda console
   - Set test events using JSON from `test_events/`

4. **Test Functions**
   - Use Lambda console test events
   - Check CloudWatch logs to verify successful execution

5. **Optional**
   - You can integrate Lambda with API Gateway for REST API access.

---

## Logging
- CloudWatch logs automatically show:
  - Execution success messages
  - Errors and exceptions
- Access via: CloudWatch → Log groups → `/aws/lambda/<function-name>`
