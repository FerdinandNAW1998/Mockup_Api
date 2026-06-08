from process import hit_api, create_data
import json

with open('config/header.json') as head, open('config/value_blacklist.json') as val:
    config = {**json.load(head), **json.load(val)}

def sub_main(vendors, condition,nik):
    url = config["url"]
    endpoints = config["endpoints"]["blacklists"]
    requests = config["requests"]["blacklists"]
    responses = config["responses"]["blacklists"]
    
    for vendor in vendors:
        endpoint_url = endpoints.get(vendor, '')
        response = {}

        if vendor == "blacklist_npl_check":
            if condition == "true":
                response = responses[vendor].get("positive_response", {})
            elif condition == "false":
                response = responses[vendor].get("negative_response", {})
            else:
                response = responses[vendor].get("timeout_response", {})
        
        elif vendor == "blacklist_check":
            if condition == "true":
                response = responses[vendor].get("positive_response", {})
            elif condition == "false":
                response = responses[vendor].get("negative_response", {})
            else:
                response = responses[vendor].get("timeout_response", {})
        
        elif vendor == "blacklist_hp_check":
            if condition == "true":
                response = responses[vendor].get("positive_response", {})
            elif condition == "false":
                response = responses[vendor].get("negative_response", {})
            else:
                response = responses[vendor].get("timeout_response", {})
        
        else:
            print(f"Warning: Unknown vendor '{vendor}', no response configured.")
        
        if not isinstance(response, dict):
            print(f"Warning: Response for {vendor} is not a dictionary, defaulting to empty dictionary.")
            response = {}

        data = create_data(endpoint_url, nik, vendor, requests, response)
        hit_api(url, config["header"], data)
