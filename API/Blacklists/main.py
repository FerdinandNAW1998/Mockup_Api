from sub_main import sub_main
import json
with open('config/header.json') as head, open('config/value_blacklist.json') as val:
    config = {**json.load(head), **json.load(val)}

def main():
    nik =  "3522090703930004" #nik yang mau di mockup
    vendors = config["vendors"]["blacklist"]
    conditions = config["conditions"]
    
    for vendor in vendors:
        if vendor == "blacklist_npl_check":
            condition = conditions["true"] 
        elif vendor == "blacklist_check":
            condition = conditions["true"]
        elif vendor == "blacklist_hp_check":
            condition = conditions["true"]
        else:
            condition = "false"

        sub_main([vendor], condition,nik)

if __name__ == "__main__":
    main() 
    
