import boto3
from PIL import Image
import os

s3 = boto3.client('s3')

OUTPUT_BUCKET = "student-resized-images"

def lambda_handler(event, context):

    # Get bucket name
    bucket = event['Records'][0]['s3']['bucket']['name']

    # Get uploaded file name
    key = event['Records'][0]['s3']['object']['key']

    # Temporary file paths
    download_path = '/tmp/' + key
    upload_path = '/tmp/resized-' + key

    # Download image from S3
    s3.download_file(bucket, key, download_path)

    # Open image
    image = Image.open(download_path)

    # Resize image
    image = image.resize((800, 600))

    # Save resized image
    image.save(upload_path)

    # Upload resized image to output bucket
    s3.upload_file(upload_path, OUTPUT_BUCKET, key)

    return {
        'statusCode': 200,
        'body': f'{key} resized successfully.'
    }
