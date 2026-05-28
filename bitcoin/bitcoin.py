import requests
import json
import sys
# Link for API query
# rest.coincap.io/v3/assets/bitcoin?apiKey=4c411d9c835a22045e3d45ffd3884f581b005dbc33bb71e7e8fbe5a18c6c106d

# query coincap API for bitcoin data
#response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=4c411d9c835a22045e3d45ffd3884f581b005dbc33bb71e7e8fbe5a18c6c106d")
#print(json.dumps(response.json(), indent = 2))

# save API query as json
#response = response.json()

# get price in USD
#data = response["data"]
#price = data["priceUsd"]

if len(sys.argv) < 2:
    sys.exit("Missing command-line argument")
elif sys.argv[1].isalpha() == True:
    sys.exit("Command-line argument is not a number")
else:
    try:
        amount = float(sys.argv[1])
    except IndexError:
        pass
    except ValueError:
        pass
    else:
        try:
            response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=4c411d9c835a22045e3d45ffd3884f581b005dbc33bb71e7e8fbe5a18c6c106d")
        except requests.RequestException:
            pass
        else:
            response = response.json()
            data = response["data"]
            price = float(data["priceUsd"])
            final_price = float(amount * price)
            print(f"${final_price:,.4f}")
