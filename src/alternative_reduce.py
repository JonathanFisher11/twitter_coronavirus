#!/usr/bin/env python3
import argparse, os, re, json, datetime
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument('--hashtags', nargs='+', required=True)
parser.add_argument('--input_folder', default='outputs')
args = parser.parse_args()

series = {tag: {} for tag in args.hashtags}

for name in os.listdir(args.input_folder):
    if not name.endswith('.lang'):
        continue
    m = re.search(r'geoTwitter(\d\d)-(\d\d)-(\d\d)', name)
    if not m:
        continue
    yy, mm, dd = map(int, m.groups())
    day = datetime.date(2000 + yy, mm, dd).timetuple().tm_yday
    with open(os.path.join(args.input_folder, name)) as f:
        counts = json.load(f)
    for tag in args.hashtags:
        series[tag][day] = sum(counts.get(tag, {}).values())

plt.figure(figsize=(12, 6))
for tag in args.hashtags:
    days = sorted(series[tag])
    plt.plot(days, [series[tag][d] for d in days], label=tag)

plt.xlabel('Day of year (2020)')
plt.ylabel('# of tweets')
plt.title('Daily hashtag usage (2020)')
plt.legend()
plt.tight_layout()

out = 'alternative_reduce_' + '_'.join(t.lstrip('#') for t in args.hashtags) + '.png'
plt.savefig(out, dpi=300)
plt.close()
print('saved', out)
