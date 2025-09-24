from sqlalchemy import MetaData, Table, Column, Integer, String

metadata_obj = MetaData()


workers_table = Table(
    'workers',
    metadata_obj,
    Column('worker_id', Integer, primary_key=True),
    Column('username', String(50), nullable=False)
)

employee_table = Table(
    'employees',
    metadata_obj,
    Column('employee_id', Integer, primary_key=True, nullable=False),
    Column('username', String(50), nullable=False)
)

customer_table = Table(
    'customers',
    metadata_obj,
    Column('customer_id', Integer, primary_key=True, nullable=True),
    Column('username', String(50), nullable=False)
)