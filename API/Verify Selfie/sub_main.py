from process import hit_api, create_data
import json

with open('config/header.json') as head, open('config/value_verify_selfie.json') as val:
    config = {**json.load(head), **json.load(val)}

def sub_main(vendors, condition, nik):
    url = config["url"]
    endpoints = config["endpoints"]["verify_selfies"]
    requests = config["requests"]["verify_selfies"]
    responses = config["responses"]["verify_selfies"]

    condition_map = {
        "true": "positive_response",
        "false": "negative_response"
    }

    for vendor in vendors:
        endpoint_url = endpoints.get(vendor, "")
        response_key = condition_map.get(condition, "timeout_response")
        response = responses.get(vendor, {}).get(response_key, {})
        data = create_data(endpoint_url, nik, vendor, requests, response)
        hit_api(url, config["header"], data)