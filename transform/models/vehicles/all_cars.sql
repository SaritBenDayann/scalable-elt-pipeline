-- Staging model which pulls raw data and acts as the base layer.
select *
from {{ source('my_source', 'car_inventory') }}