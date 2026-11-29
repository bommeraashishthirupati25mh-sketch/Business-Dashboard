#!/bin/bash
curl -s -m 120 -X POST --data "$1" http://127.0.0.1:8765; echo
