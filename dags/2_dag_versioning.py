from airflow.sdk import dag, task


@dag(
        dag_id="version_dag",
)

def version_dag():

    @task.python
    def first_task():
        print("This is the first task")

    @task.python
    def second_task():
        print("This is the second task")

    @task.python
    def third_task():
        print("This is the third task")

    @task.python
    def version_task():
        print("This is the version task. Add Dag Version")

    first = first_task()
    second = second_task()
    third = third_task()
    fourth = version_task()

    first >> second >> third >> fourth



version_dag()