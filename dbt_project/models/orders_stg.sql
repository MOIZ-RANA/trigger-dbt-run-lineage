{{ config(materialized='table') }}

with source_data as (
    select 
        OrderID as order_id,
        CustomerID,
        Product AS product_name,
        Quantity AS Qty,
        Amount,
        OrderDate AS order_date
    from {{ source('snowflake_raw', 'ORDERS') }}
)

select * from source_data