provider "aws" {
  region = "eu-north-1"
}

resource "aws_instance" "app_server" {
  ami = "ami-0705384c0b33c194c" 
  instance_type = "t3.micro"
  # Use an existing EC2 key pair name so you can SSH into the instance
  # Set this value in terraform.tfvars (ssh_key_name)
  key_name = var.ssh_key_name

  tags = {
    Name = "Microservices-Host"
  }

  vpc_security_group_ids = [aws_security_group.main_sg.id]
}

resource "aws_security_group" "main_sg" {
  name = "app_sg"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 3000
    to_port     = 3000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 9090
    to_port     = 9090
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}