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
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "student_data" {
  bucket = aws_s3_bucket.student_data.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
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
      Action = ["s3:GetObject", "s3:PutObject"]
      Resource = "${aws_s3_bucket.student_data.arn}/*"
    }]
  })
}

resource "aws_security_group" "administration" {
  name = "cps5981-administration"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }
}

resource "aws_cloudtrail" "audit" {
  name                          = "cps5981-audit"
  s3_bucket_name                = aws_s3_bucket.student_data.id
  enable_log_file_validation    = true
  include_global_service_events = true
}

