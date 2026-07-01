
  
    

create or replace transient table airflow_dbt_db.airflow_dbt_schema.orders_stg
    
    
    
    as (

with source_data as (
    select 
        OrderID as order_id,
        CustomerID,
        Product AS product_name,
        Quantity AS Qty,
        Amount,
        OrderDate AS order_date
    from airflow_dbt_db.airflow_dbt_schema.ORDERS
)

select * from source_data
    )
;


  