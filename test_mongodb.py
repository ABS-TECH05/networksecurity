from pymongo import MongoClient
uri = "mongodb+srv://bhargavasurya05_db_user:Abs1505@cluster0.mtwsepe.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)