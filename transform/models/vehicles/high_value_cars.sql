-- Identifies the top 10% most expensive vehicles within each manufacturing year for portfolio risk analysis.
with ranked_cars as (
    select
        *,
        ntile(100) over (
            partition by year
            order by price desc
        ) as year_price_percentile
    from {{ ref('all_cars') }}
)

select *
from ranked_cars
where year_price_percentile <= 10
order by
    year desc,
    price desc