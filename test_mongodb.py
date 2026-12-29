from pymongo.mongo_client import MongoClient
uri = "mongodb+srv://prabhastangudu344_db_user:<Password>@cluster0.5gtmvbg.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)