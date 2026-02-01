uw_token = os.environ('UW_TOKEN')
headers = {'Accept': 'application/json,  text/plain', 'Authorization': uw_token}
url = 'https://api.unusualwhales.com/api/option-trades/flow-alerts'
params = {
    'issue_types[]: ["Common Stock", "ADR"]',
    'min_premium' : 200_000,
    'min_volume_oi_ratio': 1, 
    'rule_name[]': ['RepeatedHits', 'RepeatedHitsAscendingFill', 'RepeatedHitsDescendingFill'],
}

r = requests.get(url, headers=headers, params=params)
r.status_code
