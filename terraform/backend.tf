# Partial configuration: the real values live in backend.hcl (git-ignored).
# Initialize with: terraform init -backend-config=backend.hcl
terraform {
  backend "s3" {}
}