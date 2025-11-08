from serverless_snacks.serverless_snacks_stack import ServerlessSnacksStack
import aws_cdk as core
import aws_cdk.assertions as assertions


def test_sqs_queue_created():
    app = core.App()
    stack = ServerlessSnacksStack(app, "potential-octo-potato")
    template = assertions.Template.from_stack(stack)

    # Should have a Lambda for creating orders.
    template.has_resource_properties("AWS::Lambda::Function", {
        "Name": "CreateOrderFunction"
    })

    # Should have a DynamoDB table.
    template.has_resource_properties("AWS::DynamoDB::Table", {
        "Name": "Orders"
    })

    # Should have a Lambda for updating orders.
    template.has_resource_properties("AWS::Lambda::Function", {
        "Name": "UpdateOrderFunction"
    })
