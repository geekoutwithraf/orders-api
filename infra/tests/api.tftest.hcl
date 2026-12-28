mock_provider "aws" {}

variables {
  vpc_id    = "vpc-example"
  subnet_id = "subnet-example"
  ami_id    = "ami-example"
}

run "instance_is_small" {
  command = plan

  assert {
    condition     = aws_instance.api.instance_type == "t4g.small"
    error_message = "The API runs on a t4g.small."
  }
}
