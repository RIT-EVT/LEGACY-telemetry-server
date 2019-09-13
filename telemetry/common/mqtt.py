"""
API for sending and receiving data across MQTT. Sends the serialized representation
of a model over MQTT to a specific topic that can then be re-read
"""
from google.protobuf.message import Message
import paho.mqtt.client as paho


class MQTTSender:
    def __init__(self, host: str):
        """
        Creates an MQTT client based on the provided host.

        host (str): The location of the MQTT broker
        """
        self.client = paho.Client()
        self.client.connect(host)

    def send(self: MQTTSender, topic: str, data: Message) -> None:
        """
        Sends the protobuf message over MQTT to a specific topic

        topic (str): The topic to send the data to
        data (str): The information stored in a protobuf to send over MQTT
        """
        raw_data = data.SerializeToString()
        self.client.publish(topic, raw_data)
