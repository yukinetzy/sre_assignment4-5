output "instance_ip" {
  description = "Public IP of the provisioned instance"
  value       = aws_instance.app_server.public_ip
}
