import requests
import json

def hit_api(url, headers, data):
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        response.raise_for_status() 
        response_data = response.json()
        
        print(f"Request to {url} was successful!")
        print("Response:", response_data)
    except requests.exceptions.RequestException as e:
        print(f"Error hitting API {url}: {e}")

def replace_nik_in_requests(requests, nik):
    for vendor, request_data in requests.items():
        if isinstance(request_data, dict): 
            for key, value in request_data.items():
                if isinstance(value, str) and "{{nik}}" in value:
                    request_data[key] = value.replace("{{nik}}", nik)
        else:
            print(f"Warning: Request data for vendor {vendor} is not a dictionary. Skipping.")
    return requests

def create_data(endpoint, nik, vendor, requests, response):
    updated_requests = replace_nik_in_requests(requests, nik)

    if not isinstance(response, dict):
        print(f"Warning: Response for vendor {vendor} is not a dictionary. Defaulting to empty dictionary.")
        response = {}

    vendor_requests = updated_requests.get(vendor, {})
    vendor_response = response if response else {}

    return {
        "url": endpoint,
        "description": f"{endpoint} - API_MOCKUP",
        "json_request": vendor_requests,
        "json_response": vendor_response
    }
