def lambda_handler(event, context):
    print("Hello from Lambda!")
    print(f'event: {event}')
    print(f'context: {context}')
    return_json = {
        'statusCode': 200,
        'body': 'Hello from Lambda!'
    }
    return return_json
