from database import MongoDatabase

db = MongoDatabase("logs_db")

# # Example usage
# for i in range(4):
#     db.insert_pipeline_log({"message" : "Pipeline started"})


print(db.get_pipeline_logs())