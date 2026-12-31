variable "name_prefix" {
  description = "Prefix used in resource names"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC"
  type        = string
}

variable "vpc_cidr" {
  description = "CIDR block of the VPC (the load balancer may send HTTP traffic inside it)"
  type        = string
}

variable "public_subnet_ids" {
  description = "IDs of the public subnets the load balancer is placed in"
  type        = list(string)
}