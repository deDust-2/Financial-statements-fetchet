import os
import requests

# url
url = "https://api3.oslo.oslobors.no/v1/newsreader/list"
save_path = os.path.expanduser("~/Desktop/elimp")
BASE_URL = "https://api3.oslo.oslobors.no/v1/newsreader"

# step 1 -- get list
response = requests.post(url=url, params={"issuer": 12838})
messages = response.json()["data"]["messages"]

# step 2 -- filter for relevant categories
relevant_ids = []

for item in messages:
    for cat in item["category"]:
        if cat["category_no"].upper() in ("ÅRSRAPPORT", "HALVÅRSRAPPORT"):
            if item["numbAttachments"] > 0:
                relevant_ids.append(item["messageId"])
            break  
#relevant_ids = relevant_ids[0] # neste: hent kun første id


# step 3 -- fetch attachmentID and download
for message_id in relevant_ids:
    r = requests.get(f"{BASE_URL}/message", params={"messageId": message_id})
    message_data = r.json()["data"]["message"]


    for attachment in message_data["attachments"]:
        attachment_id = attachment["id"]
        filename = attachment["name"]

        # download the attachment
        download_url = requests.get(f"{BASE_URL}/attachment", params={
            "messageId": message_id,
            "attachmentId": attachment_id
            })

        filepath = os.path.join(save_path, filename)
        with open(filepath, "wb") as f:
            f.write(download_url.content)

        print(f"Downloaded: {filename} to {filepath}")
