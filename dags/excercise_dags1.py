"""
Trying out dag creation
"""

#imports
from airflow.sdk import dag, task
from pendulum import datetime 


# dag definitions
@dag(
    schedule = "@daily",
    start_date = datetime(2025, 1, 1),
    description = "This dag is for creating tasks to be put on schedule",
    tags = ["excercise", "dag", "learning"],
    max_consecutive_failed_dag_runs = 3,

)

def my_dag():
    #creating tasks
    @task
    def task_a():
        print("This is Task A.")

    @task
    def task_b():
        print("This is Task B.")
    @task
    def task_c():
        print("This is Task C.")
    @task
    def task_d():
        print("This is Task D.")

    task_a()>>task_b()>>task_c()>>task_d()

my_dag()







