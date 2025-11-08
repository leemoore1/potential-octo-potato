from aws_cdk import (
    # Duration,
    Stack,
    # aws_lambda
)
from constructs import Construct


class ServerlessSnacksStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # create_order = aws_lambda.Function(
        #     self, "CreateOrder", code="", handler="", runtime="python",
        #     function_name="CreateOrder")
