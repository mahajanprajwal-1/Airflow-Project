from airflow.sdk import dag, task
from airflow.operators.bash import BashOperator

@dag(
        dag_id="operator_dag",
)

def operator_dag():

    @task.python
    def first_task():
        print("This is the first task")

    @task.python
    def second_task():
        print("This is the second task")

    @task.bash
    def bash_task_modern():
        return "echo http"

    @task.bash
    def bash_task_modern():
        return "echo https://airflow.apache.org/"

    bash_task_oldschool = BashOperator(
    task_id="bash_task_oldschool",
    bash_command="echo https://airflow.apache.org/",
    )



    first = first_task()
    second = second_task()
    bash_modern = bash_task_modern()
    bash_old = bash_task_oldschool

    first >> second >> bash_modern >> bash_task_oldschool



operator_dag()