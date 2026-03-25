-- Calculates baseline statistics per brand and model for anomaly detection.
select
    brand,
    model,

    min(year) as min_year,
    median(year) as median_year,
    max(year) as max_year,

    min(mileage) as min_mileage,
    median(mileage) as median_mileage,
    max(mileage) as max_mileage,

    min(price) as min_price,
    median(price) as median_price,
    max(price) as max_price

from {{ ref('all_cars') }}
group by
    brand,
    model