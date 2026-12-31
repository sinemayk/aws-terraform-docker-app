output "autoscaling_group_name" {
  description = "Name of the Auto Scaling group"
  value       = aws_autoscaling_group.app.name
}

output "security_group_id" {
  description = "ID of the instances' security group"
  value       = aws_security_group.web.id
}