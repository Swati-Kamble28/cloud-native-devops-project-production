variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "eu-central-1"
}

variable "project_name" {
  description = "Project name prefix"
  type        = string
  default     = "cloud-native-devops-project"
}

variable "environment" {
  description = "Deployment environment (e.g. production, staging)"
  type        = string
  default     = "production"
}

variable "instance_type" {
  description = "EC2 instance type — t3.small minimum recommended for Flask + monitoring stack"
  type        = string
  default     = "t3.small"
}

variable "public_key_path" {
  description = "Absolute path to your SSH public key (tilde ~ is supported)"
  type        = string
  default     = "~/.ssh/id_rsa.pub"
}

variable "allowed_cidr" {
  description = "CIDR block allowed to access SSH, app, Grafana, and Prometheus. Set to your IP: e.g. 203.0.113.5/32"
  type        = string
  # No default — must be set explicitly in terraform.tfvars to avoid open access
}
