from dataclasses import dataclass


@dataclass(frozen=True)
class DeliveryPolicy:
    endpoint: str


def load_delivery_policy(settings):
    return DeliveryPolicy(endpoint=settings["endpoint"])
