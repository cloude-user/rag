# Technical Architecture: Project Nova

## 1. Project Overview
Nova manages message ingestion and transformation for 13 distinct queues. 
- **Untransformed Queues:** 10 (Queue 1 through Queue 10).
- **Transformed Queues:** 3 (QAM, QAMD, QAMDC).

## 2. Data Ingestion & Messaging Layer
- **Source:** IBM MQ.
- **Ingestion:** ECS Source Connectors ingest messages into Confluent Kafka topics.
- **Topic Structure:** Each of the 13 queues consists of 5 dedicated topics:
    1. `raw-topic`: Initial landing.
    2. `processed-topic`: Post-validation.
    3. `curated-topic`: Post-transformation.
    4. `processed-dlq`: Dead Letter Queue for validation failures.
    5. `curated-dlq`: Dead Letter Queue for transformation failures.

## 3. Processing Logic
### Validation Layer (Lambda)
- **Action:** Consumes from `raw-topic`.
- **Idempotency:** Checked via **Amazon DynamoDB**.
- **Routing:** Validated messages go to `processed-topic`; failures go to `raw-dlq`.

### Transformation Layer (Lambda)
- **Untransformed (Queues 1-10):** These perform a "bypass" logic, moving data to the curated topic without schema changes.
- **Transformed (QAM, QAMD, QAMDC):** These perform external API calls to enrich data before sending to `curated-topic`.

### Distribution & Sink
- **Distribution Service:** Consumes from `curated-topic` (Avro format) and validates against the **Aurora Database**.
- **Egress:** ECS Sync Connectors move processed messages back to IBM MQ outbound queues.