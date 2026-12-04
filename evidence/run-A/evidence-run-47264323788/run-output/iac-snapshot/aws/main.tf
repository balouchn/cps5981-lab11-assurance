terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
      version = "5.82.2"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "student_data" {
  bucket = "cps5981-student-data-example"
}

resource "aws_s3_bucket_acl" "student_data" {
  bucket = aws_s3_bucket.student_data.id
  acl    = "public-read"
}

resource "aws_iam_role" "deploy" {
  name = "cps5981-deploy"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = { Service = "ec2.amazonaws.com" }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "deploy" {
  role = aws_iam_role.deploy.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = "*"
      Resource = "*"
    }]
  })
}

resource "aws_security_group" "administration" {
  name = "cps5981-administration"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_cloudtrail" "audit" {
  name                          = "cps5981-audit"
  s3_bucket_name                = aws_s3_bucket.student_data.id
  enable_log_file_validation    = false
  include_global_service_events = false
}

