output "dns_name" {
  description = "DNS name of the load balancer"
  value       = aws_lb.main.dns_name
}

output "security_group_id" {
  description = "ID of the load balancer security group"
  value       = aws_security_group.alb.id
}

output "target_group_arn" {
  description = "ARN of the target group (available once the listener exists)"
  value       = aws_lb_target_group.app.arn

  depends_on = [aws_lb_listener.http]
}