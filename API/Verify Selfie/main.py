from sub_main import sub_main
import json
with open('config/header.json') as head, open('config/value_verify_selfie.json') as val:
    config = {**json.load(head), **json.load(val)}

def main():
    nik = '3525162411960001' #isi dengan nik sendiri
    vendors = config["vendors"]["verify_selfies"]
    conditions = config["conditions"]
    
    for vendor in vendors:
        if vendor == 'asliri':
            condition = conditions["true"]
        elif vendor == 'vida':
            condition = conditions["true"]
        elif vendor == 'privy':
            condition = conditions["true"]
        else:
            condition = "false"

        sub_main([vendor], condition, nik)

if __name__ == "__main__":
    main()
    # { url: "asli_ri/verify_biometric", "mockup_payload.other":'3508101905980001' }