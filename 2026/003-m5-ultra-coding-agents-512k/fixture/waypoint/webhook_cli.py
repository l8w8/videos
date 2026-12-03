import argparse

from .webhook_config import load_delivery_policy


def policy_from_args(args):
    cli = argparse.ArgumentParser(prog="waypoint-webhook")
    cli.add_argument("--endpoint", required=True)
    return load_delivery_policy(vars(cli.parse_args(args)))
