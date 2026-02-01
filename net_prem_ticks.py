import http.client

conn = http.client.HTTPSConnection("api.unusualwhales.com")

headers = {
    'Accept': "application/json, text/plain",
    'Authorization': "Bearer 123"
}

conn.request("GET", "/api/stock/{ticker}/net-prem-ticks", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))