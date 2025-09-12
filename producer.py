import json
import os

from gcn_kafka import Producer
from dotenv import load_dotenv

TOPIC = 'gcn.notices.lsst.alerts'

# Load environment variables
load_dotenv()
client_id = os.getenv("GCN_CLIENT_ID")
client_secret = os.getenv("GCN_CLIENT_SECRET")

def produce():
    producer = Producer(client_id=client_id, client_secret=client_secret)
    data = json.dumps({
        '$schema': 'https://gcn.nasa.gov/schema/vX.Y.Z/gcn/notices/mission/SchemaName.schema.json',
        'key': 'value'
    }).encode()
    producer.produce(TOPIC, data)
    producer.flush()