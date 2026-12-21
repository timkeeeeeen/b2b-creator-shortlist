# B2B creator shortlist

[Compare two topics in your browser](https://timkeeeeeen.github.io/b2b-creator-shortlist/). See which LinkedIn creators cover both, filter by name, and download the results as a CSV. The demo counts matching creators. It cannot tell you how many followers they share.

## Plan a sponsorship budget

[Open the budget notebook](sponsorship-budget.ipynb) or [run your own copy in Colab](https://colab.research.google.com/github/timkeeeeeen/b2b-creator-shortlist/blob/main/sponsorship-budget.ipynb). Enter a budget and compare newsletter, podcast and YouTube placements. The notebook loads advertised prices from the directory and calculates the cost of a mixed plan at three price points.

## Command line

Search [B2B Influencers](https://b2binfluencer.marketing/) from your terminal and save the results as a CSV. You need Python 3.9 or later. The script uses the standard library and needs no API key.

## Find creators

Suppose you want to sponsor a LinkedIn post about cybersecurity. Start with 60 profiles so you can compare recent posts.

```sh
python3 shortlist.py --topic cybersecurity --platform linkedin --limit 60 > security.csv
```

To narrow your search to profiles with published prices, add `--has-rates`. For a keyword search across topics, try this command.

```sh
python3 shortlist.py --q "supply chain" --limit 10 > supply.csv
```

Every row includes the creator’s name, profile URL, and topics. The API returns different fields depending on the search. LinkedIn results can include a LinkedIn URL and LinkedIn follower count. Broader searches can include platforms, a general follower count, the latest post date, and the number of items summarized. Blank cells mean the API returned no value.

## Research sponsorships with an AI assistant

Use the [B2B sponsorship shortlist skill](skills/b2b-sponsorship-shortlist/SKILL.md) with the public MCP server or HTTP API. It checks the publication behind a rate and keeps minimum spend separate from the cost per issue.

Try asking your assistant to compare cybersecurity newsletters and podcasts for a $1,500 campaign aimed at identity engineers. Ask for one recent example from each publisher, a link to the rate card and the minimum amount you would have to spend.

## Check the sources

Open the profile URL and read the original posts before you contact anyone. Topic matches tell you what a creator covers. Ask the creator who reads their work and what they charge today.

The script requests up to 50 profiles per page and skips duplicate URLs. It defaults to 20 profiles and caps each export at 500. If a request fails, discard the partial file. Cite each creator’s profile when sharing research and follow the [data terms](https://b2binfluencer.marketing/terms/).

[Topic IDs](https://b2binfluencer.marketing/api/topics) · [API and MCP documentation](https://b2binfluencer.marketing/for-agents/) · [Research methodology](https://b2binfluencer.marketing/methodology/)
