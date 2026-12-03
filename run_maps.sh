#!/bin/sh
mkdir -p logs outputs

for file in /data/Twitter\ dataset/geoTwitter20-*; do
    nohup python3 src/map.py --input_path="$file" > "logs/$(basename "$file").log" 2>&1 &
done
