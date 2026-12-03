#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_path',required=True)
parser.add_argument('--key',required=True)
parser.add_argument('--percent',action='store_true')
args = parser.parse_args()

# imports
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
import json
from collections import Counter,defaultdict

# open the input path
with open(args.input_path) as f:
    counts = json.load(f)

# normalize the counts by the total values
if args.percent:
    for k in counts[args.key]:
        counts[args.key][k] /= counts['_all'][k]

# print the count values
items = sorted(counts[args.key].items(), key=lambda item: (item[1],item[0]), reverse=True)
for k,v in items:
    print(k,':',v)

t10 = sorted(items[:10], key=lambda item: (item[1], item[0]))
keys = [item[0] for item in t10]
values = [item[1] for item in t10]

fig, ax = plt.subplots(figsize=(10,6))
ax.bar(keys, values)

x_label = 'Country' if 'country' in args.input_path.lower() else 'Language'
y_label = '% of tweets' if args.percent else '# of tweets'

ax.set_xlabel(x_label)
ax.set_ylabel(y_label)
ax.set_title(f'Top 10 {x_label} for {args.key}')
ax.tick_params(axis='x',rotation=45)

plt.tight_layout()

base_name = os.path.basename(args.input_path)
safe_key = args.key.lstrip('#')
suffix = '_percent' if args.percent else ''
out_path = f'{base_name}_{safe_key}{suffix}.png'
title_key = args.key if args.key.isascii() else 'Korean coronavirus hashtag'
ax.set_title(f'Top 10 {x_label} for {title_key}')

plt.savefig(out_path, dpi=300)
plt.close(fig)
