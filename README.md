# AWS Serverless CRUD Project

This project demonstrates a simple **CRUD system** using **AWS Lambda**, **DynamoDB**, and **CloudWatch** for logging.

## Project Overview

- Four Lambda functions for CRUD operations:
  - `create_item.py` → Insert new data
  - `read_item.py` → Read existing data
  - `update_item.py` → Update fields
  - `delete_item.py` → Delete data
- Uses a DynamoDB table called `learner` with `learner_id` as the primary key.
- Logs all execution messages in CloudWatch.
- Lambda execution role: `lambda-to-access-dynamodb` with **full DynamoDB** and **CloudWatch Events access**.

## How It Works

1. Lambda functions read input from the `event` object.
2. Operations are performed using **boto3** library.
3. Responses return **HTTP status codes** and messages in JSON format.
4. CloudWatch automatically logs outputs and errors.

## Learnings

- How to connect Lambda to DynamoDB
- How to safely insert data (`ConditionExpression`) and update only specific fields
- How to read input from events and handle errors
- Importance of primary keys and proper data types
- Using CloudWatch for logging and debugging

## Test Events

Sample JSON test events are included in `test_events/`.

## Tags

#AWS #Lambda #DynamoDB #Serverless #Python #CloudComputing #LearningByDoing
