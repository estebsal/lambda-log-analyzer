#!/usr/bin/env python3
import json
import logging
from datetime import datetime
from log_analyzer import LogAnalyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def lambda_handler(event, context):
    logger.info("Lambda function started")
    try:
        bucket = event.get('bucket', 'test-bucket')
        key = event.get('key', 'test.log')
        log_content = get_log_content(bucket, key)
        analyzer = LogAnalyzer()
        results = analyzer.analyze(log_content)
        results['metadata'] = {'bucket': bucket, 'key': key, 'timestamp': datetime.now().isoformat()}
        alerts = generate_alerts(results)
        results['alerts'] = alerts
        logger.info("Analysis completed")
        return {'statusCode': 200, 'body': json.dumps(results, indent=2)}
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return {'statusCode': 500, 'body': json.dumps({'error': str(e)})}

def get_log_content(bucket, key):
    logs = [
        "2026-03-31 10:00:01 INFO Application started",
        "2026-03-31 10:00:15 WARNING High memory usage: 85%",
        "2026-03-31 10:00:20 ERROR Database connection timeout",
        "2026-03-31 10:00:21 ERROR Failed to fetch user data",
        "2026-03-31 10:00:45 CRITICAL System overload detected",
        "2026-03-31 10:00:50 WARNING CPU usage: 95%"
    ]
    return chr(10).join(logs)

def generate_alerts(results):
    alerts = []
    summary = results['summary']
    if summary['critical'] > 0:
        alerts.append(f"CRITICAL: {summary['critical']} critical errors")
    if summary['error_rate'] > 5.0:
        alerts.append(f"HIGH ERROR RATE: {summary['error_rate']:.2f}%")
    return alerts

if __name__ == "__main__":
    test_event = {'bucket': 'test', 'key': 'app.log'}
    class MockContext:
        aws_request_id = 'test-123'
    result = lambda_handler(test_event, MockContext())
    print(json.dumps(json.loads(result['body']), indent=2))
