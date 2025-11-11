import requests
import json

# Disable warnings about insecure connections (iDRAC often uses self-signed certs)
requests.packages.urllib3.disable_warnings()

# iDRAC connection details
idrac_ip = '192.168.1.100'  # Replace with your iDRAC IP
username = 'root'           # Replace with your iDRAC username
password = 'calvin@123'         # Replace with your iDRAC password

# Firmware image URL accessible by iDRAC (HTTP/HTTPS)
firmware_image_url = 'http://example.com/firmware/M7725_FPGA_Firmware_TC61N_WN64_1.0.1_A00_02.EXE'

# Redfish firmware update endpoint
url = f"https://{idrac_ip}/redfish/v1/UpdateService/Actions/UpdateService.SimpleUpdate"

# JSON payload for firmware update
payload = {
    "ImageURI": firmware_image_url,
    "TransferProtocol": "HTTP"
}

# Make POST request to trigger firmware update
response = requests.post(url, auth=(username, password), headers={"Content-Type": "application/json"},
                         data=json.dumps(payload), verify=False)

if response.status_code in [200, 202]:
    print("Firmware update initiated successfully.")
else:
    print(f"Firmware update failed with status code {response.status_code}: {response.text}")
