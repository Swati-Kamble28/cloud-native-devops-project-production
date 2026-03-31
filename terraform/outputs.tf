output "instance_public_ip" {
  value = aws_instance.devops_server.public_ip
}

output "instance_public_dns" {
  value = aws_instance.devops_server.public_dns
}

output "ssh_command" {
  description = "SSH command to connect to the instance"
  value       = "ssh -i ${pathexpand(var.public_key_path)} ubuntu@${aws_instance.devops_server.public_ip}"
}

output "security_group_id" {
  description = "Security group ID for reference"
  value       = aws_security_group.devops_sg.id
}
