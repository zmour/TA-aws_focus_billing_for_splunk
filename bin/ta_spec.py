"""API description of this add-on, read by ta_core."""
ADDON = "TA-aws_focus_billing_for_splunk"
ROOT = "ta_aws_focus_billing_for_splunk"
STREAMS = {'aws_focus_billing_s3': {'sourcetype': 'aws:billing:focus',
                          's3_endpoint': '',
                          'spec': {'handler': 's3', 'format': 'csv', 'time': 'ChargePeriodStart'}}}
