# Smart IT Frame Cloud Identity PoC

This Proof of Concept demonstrates a basic cloud identity solution in AWS and Azure (primarily AWS in this version) with a focus on automation through Terraform. It includes examples of Infrastructure as Code (IaC), basic Python logic with mocks for identity integration (simulated), and a skeleton CI/CD pipeline.

**Components:**

*   **Terraform (terraform/main.tf):** Provisions basic AWS resources (e.g., IAM role) for identity management.
*   **Python (src/main.py):**  Contains Python logic (mocked in this PoC) for interacting with AWS IAM.  Ideally, this would be the entrypoint for more complex logic, such as calling PingFederate/Okta APIs to create federated users.
*   **Pytest (tests/test_main.py):**  Unit tests for the Python logic.
*   **Makefile:** Provides a 'test' target to run the Pytest suite.
* CI/CD: This is a conceptual placeholder; full CI/CD implementation would involve using GitHub Actions, Azure DevOps, or similar to automate Terraform deployment and testing.

**Assumptions:**

*   AWS CLI is configured with appropriate credentials.
*   Terraform is installed and configured.
*   Python 3.6+ is installed.

**To Run:**

1.  `cd` into the project directory.
2.  Run `make test` to execute the tests.
3.  (Optional) Initialize Terraform: `terraform init`
4.  (Optional) Plan Terraform: `terraform plan`
5.  (Optional) Apply Terraform: `terraform apply`

**Disclaimer:** This is a simplified PoC and does not represent a production-ready solution.  Consider robust error handling, state management, and security best practices in a real-world implementation. Also, the Azure code will be mocked for this PoC. Actual Azure integration requires Azure CLI and appropriate credentials, alongside Azure-specific Terraform providers.
