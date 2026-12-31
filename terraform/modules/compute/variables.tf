variable "name_prefix" {
  description = "Prefix used in resource names"
  type        = string
}

variable "project_name" {
  description = "Project name (used in instance tags)"
  type        = string
}

variable "environment" {
  description = "Environment name (used in instance tags)"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC"
  type        = string
}

variable "subnet_ids" {
  description = "Subnets the Auto Scaling group launches instances into"
  type        = list(string)
}

variable "alb_security_group_id" {
  description = "Security group of the load balancer (allowed to reach the instances)"
  type        = string
}

variable "target_group_arn" {
  description = "ARN of the target group the instances register with"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
}

variable "docker_image" {
  description = "Docker image to run on the instances"
  type        = string
}

variable "app_version" {
  description = "Value of the APP_VERSION environment variable passed to the container"
  type        = string
}

variable "asg_min_size" {
  description = "Minimum number of instances"
  type        = number
}

variable "asg_desired_capacity" {
  description = "Initial desired number of instances"
  type        = number
}

variable "asg_max_size" {
  description = "Maximum number of instances"
  type        = number
}

variable "cpu_target_value" {
  description = "Target average CPU utilization (%) for the scaling policy"
  type        = number
}