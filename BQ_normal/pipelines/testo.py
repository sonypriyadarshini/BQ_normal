Schedule = Schedule(cron = "* 0 2 * * * *", timezone = "GMT", emails = ["email@gmail.com"], enabled = False)
SensorSchedule = SensorSchedule(enabled = False)

with DAG(Schedule = Schedule, SensorSchedule = SensorSchedule):
    124 = Task(
        task_id = "124", 
        component = "Dataset", 
        table = {"name" : "124", "sourceType" : "Source", "sourceName" : "prophecy_databricks_qa.qa_test_dataset", "alias" : ""}
    )
    a_retest_insert = Task(
        task_id = "a_retest_insert", 
        component = "Dataset", 
        table = {
          "name": "a_retest_insert", 
          "sourceType": "Source", 
          "sourceName": "prophecy_databricks_qa.qa_test_dataset", 
          "alias": ""
        }
    )
