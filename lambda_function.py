import os
import shlex
from datetime import datetime, timezone

import boto3


def lambda_handler(event, context):
    instance_id = os.environ["INSTANCE_ID"]
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    command = f"printf '%s\\n' {shlex.quote(timestamp)} >> /var/tmp/lambda-timestamps.txt"

    ssm = boto3.client("ssm")
    response = ssm.send_command(
        InstanceIds=[instance_id],
        DocumentName="AWS-RunShellScript",
        Parameters={"commands": [command]},
    )

    return {
        "timestamp": timestamp,
        "command_id": response["Command"]["CommandId"],
    }