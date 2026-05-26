from pymongo import MongoClient
class EvaluationOperations:
    def __init__(self):
        self.client=MongoClient("mongodb://localhost:27017/")
        self.db=self.client["flightDB"]
        self.evaluations=self.db["evulations"]

    def add_evaluation(self,evaluation):
        try:
            self.evaluations.insert_one(evaluation.data_dict())
            return True
        except:
            return False
        
    def all_evaluations(self):
        return list(self.evaluations.find({},{"_id":0}))
    
    