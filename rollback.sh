#!/bin/bash

while true; do
  ALERT=$(curl -s http://prometheus:9090/api/v1/alerts | grep CanaryTooManyFailures | grep firing)

  if [ ! -z "$ALERT" ]; then
    echo "🔥 Canary failed — rolling back!"

    sed -i '/app-v2/d' /etc/nginx/conf.d/default.conf
    nginx -s reload
    exit 0
  fi

  sleep 5
done
