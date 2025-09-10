import json

from gcn_kafka import Producer

# Connect as a producer.
# Warning: don't share the client secret with others.
producer = Producer(client_id='fill me in', client_secret='fill me in')
# any topic starting with 'mission.'
topic = 'gcn.notices.lsst.alerts'
# JSON data converted to byte string format
data = json.dumps({
    '$schema': 'https://gcn.nasa.gov/schema/vX.Y.Z/gcn/notices/mission/SchemaName.schema.json',
    'key': 'value'
}).encode()
producer.produce(topic, data)
producer.flush()