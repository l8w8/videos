class TemporaryDeliveryError(Exception):
    pass


def delays(attempts: int, base: float, ceiling: float):
    if attempts < 1:
        raise ValueError("at least one attempt is required")
    return tuple(min(ceiling, base * 2 ** index) for index in range(attempts - 1))
