#!/usr/bin/env python3
"""CLI: docker-compose-helper"""
import sys, json, argparse
from datetime import datetime
def main():
    parser = argparse.ArgumentParser(description="Docker Compose Helper")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    r = {"tool": "docker-compose-helper", "v": "1.0.0", "author": "Jose Zuma"}
    print(json.dumps(r, indent=2) if args.json else f"{name} v1.0.0")
if __name__ == "__main__": main()
