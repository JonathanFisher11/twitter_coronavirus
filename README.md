# coronavirus hashtags in geotagged tweets from 2020
Counts coronavirus related hashtag usage across 1.1B geotagged tweets by language, country, and day.

## Approach
-**Map:** 'src/map.py' scans one days zip and counts hashtags by language and country
-**Reduce:** 'src/reduce.py' sums daily outputs into 'reduced.lang' and 'reduced.country'
-**Visualize:** 'src/visualize.py' plots T10 langauages or countries for a hashtag
-**Time series:** 'src/alternative_reduce.py' plots daily usage of several hashtags

## RESULTS

## '#coronavirus' by language
![#coronavirus by language](reduced.lang_coronavirus.png)

English tweets lead by a wide margin.

## '#coronavirus' by country
![#coronavirus by country](reduced.country_coronavirus.png)

The US leads with about 225,000, followed by India and Great Britain

## Korean hashtag by language
![Korean hashtag by language](reduced.lang_코로나바이러스.png)

The Korean hashtag (`#코로나바이러스`) is used almost entirely in Korean tweets

## Korean hashtag by country
![Korean hashtag by country](reduced.country_코로나바이러스.png)

South Korea accounts for about 284 of the tweets. Every other country is much less, with fewer than 10

## Hashtag use over time
![Daily hashtag usage](alternative_reduce_coronavirus_covid19_flu.png)

#coronavirus begins rising in late Jan, peaks at about 25000 per day in mid Mar. #covid19 peaks lower and later, but stays about for the rest of the year. #flu is shown for comparison, with much less usage throughout the year
