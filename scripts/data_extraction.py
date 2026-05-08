import os
import json
import pandas as pd

def load_data(path):
    data = []

    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".json"):
                with open(os.path.join(root, file), "r") as f:
                    content = json.load(f)

                    try:
                        for i in content["data"]["transactionData"]:
                            data.append({
                                "type": i["name"],
                                "amount": i["paymentInstruments"][0]["amount"],
                                "count": i["paymentInstruments"][0]["count"]
                            })
                    except:
                        pass

    return pd.DataFrame(data)