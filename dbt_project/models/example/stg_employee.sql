with raw_source as (
    select * from {{ source('DBTschema', 'Employees') }}
)

select
    EmployeeID,
    FirstName,
    LastName,
    Department,
    Salary 
from raw_source   -- <-- Points directly to your CTE above