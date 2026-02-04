from pymongo import MongoClient
user = 'root'
password = 'nMHf7paOnNzCiNuzPNVe98ZF' # CHANGE THIS TO THE PASSWORD YOU NOTED IN THE EARLIER EXCERCISE - 2
host='mongo'
#create the connection url
connecturl = "mongodb://{}:{}@{}:27017/?authSource=admin".format(user,password,host)

# connect to mongodb server
print("Connecting to mongodb server")
connection = MongoClient(connecturl)

# select the 'training' database 

db = connection.training

# select the 'mongodb_glossary' collection 

collection = db.mongodb_glossary

'''
# create documentss

docs = [{"database":"a database contains collections"}, 
        {"collection":"a collection stores the documents"},
        {"document":"a document contains the data in the form of key value pairs."}
]


# insert documents

print("Inserting documents into collection.")
db.mongodb_glossary.insert_many(docs)

# query for all documents in 'training' database and 'python' collection

documents = db.mongodb_glossary.find()

print("Printing the documents in the collection.")

for document in documents:
    print(document)
'''

# create documents
doc1 = {"database":"a database contains collections"}
doc2 = {"collection":"a collection stores the documents"}
doc3 = {"document":"a document contains the data in the form or key value pairs."}
# insert documents
print("Inserting documents into collection.")
db.collection.insert_one(doc1)
db.collection.insert_one(doc2)
db.collection.insert_one(doc3)
# query for all documents in 'training' database and 'python' collection
docs = db.collection.find()
print("Printing the documents in the collection.")
for document in docs:
    print(document)
# close the server connecton
print("Closing the connection.")
connection.close()

# close the server connecton
print("Closing the connection.")
connection.close()