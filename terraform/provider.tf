terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  # Recommended: enable remote state with locking to prevent corruption on concurrent applies.
  # Create the S3 bucket and DynamoDB table first, then uncomment:
  #
  # backend "s3" {
  #   bucket         = "your-terraform-state-bucket"
  #   key            = "cloud-native-devops-project/terraform.tfstate"
  #   region         = "eu-central-1"
  #   dynamodb_table = "terraform-state-lock"
  #   encrypt        = true
  # }
}

provider "aws" {
  region = var.aws_region
}
