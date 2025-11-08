#!/usr/bin/env python3
import aws_cdk as cdk

from serverless_snacks.serverless_snacks_stack import ServerlessSnacksStack

app = cdk.App()

ServerlessSnacksStack(app, "ServerlessSnacksStack",
                      env=cdk.Environment(
                          account='123123123123', region='eu-west-2'),
                      )

app.synth()
