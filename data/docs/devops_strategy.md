# DevOps & Deployment Strategy: Infrastructure and Application

## 1. Infrastructure Deployment (Terraform)
Our infrastructure-as-code strategy follows a strictly governed workflow to ensure stability across environments.

### Dev Environment Workflow
- **Trigger:** Pull Request (PR) raised with changes under the `terraform/` directory.
- **Checks:** - Automated Code Quality & Linting.
    - `terraform plan` output generated for review.
- **Approval:** Manual approval step required before deployment.
- **Action:** `terraform apply` executes upon approval.

### Main Branch & Tagging Policy
- **Merge to Main:** Once a PR is merged, the code enters the release phase.
- **Tagging:** Manual tag creation is required for releases. 
- **Pre-releases:** We utilize pre-release versions (e.g., `v1.0.0-alpha`, `v1.0.0-beta.1`). This allows for incremental testing before final production readiness.

### Stage & Production (TST, UAT, PROD)
- **Workflow:** Manual workflow execution.
- **Inputs:** Requires `environment` name and the specific `git tag`.
- **Logic:** The workflow checks out code specifically from the provided tag version to ensure the exact tested artifact is deployed.

## 2. Application Code Deployment
Applies to all microservices (Nova, SIP, CMS).

### CI Pipeline (Feature Branches)
- **Trigger:** Pushes to feature branches involving `src/` or `tests/`.
- **Linting:** Runs `flake8`, `black`, and static code analysis.
- **Unit Testing:** Runs `pytest`.
- **Quality Gate:** Minimum coverage requirement (80-90%). If coverage falls below this, the pipeline fails (Red Mark).

### Image Promotion & Lambda Deployment
- **Build:** Docker images are built and pushed to Amazon ECR.
- **Lambda Logic:** - New versions are created upon ECR push.
    - **Aliases:** We use `live` and `previous` aliases.
    - **Update:** The `live` alias is updated with the latest snapshots once sanity checks pass.