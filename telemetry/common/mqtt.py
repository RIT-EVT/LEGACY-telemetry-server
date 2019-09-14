"""
API for sending and receiving data across MQTT. Sends the serialized representation
of a model over MQTT to a specific topic that can then be re-read
"""
from google.protobuf.message import Message
import paho.mqtt.client as paho
from typing import Dict


class MQTTSender:
    def __init__(self, client: paho.Client, topic_relation: Dict[str, str]):
        """
        Creates an MQTT client based on the provided host.

        client (paho.Client): The client to use to send data over MQTT, assumed to be connected
        topic_relation (Dict[str, str]): A mapping between class names and the topic to send them to
        """
        self.client = client
        self.topic_relation = topic_relation

    def send(self, data: Message) -> None:
        """
        Sends the protobuf message over MQTT to a specific topic. The topic is determined by pulling the topic
        from the topic_relation that was originally passed in.

        data (str): The information stored in a protobuf to send over MQTT.
        """
        raw_data = str(data.SerializeToString())
        topic = self.topic_relation[data.__class__.__name__]
        self.client.publish(topic, raw_data)
