import pandas as pd
from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers=['localhost:29092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Lire le CSV (téléchargé au préalable)
df = pd.read_csv('data.csv')
# TRÈS IMPORTANT : Remplacer les NaN par None pour le JSON
df = df.where(pd.notnull(df), None) 

print("🚀 Streaming vers Kafka démarré...")
for index, row in df.tail(1000).iterrows(): # On prend une plage plus récente
    data = row.to_dict()
    producer.send('crypto-prices', value=data)
    print(f"✅ Envoyé : {data['time']}")
    time.sleep(0.5)