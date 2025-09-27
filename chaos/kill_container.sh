#!/bin/bash
echo "Killing one container to simulate outage..."
docker kill sre-app
sleep 5
docker start sre-app
