WITH DataWithMonthColumn AS (
    SELECT
        b.turbidity,
        EXTRACT(MONTH FROM b.measurement_timestamp) AS month
    FROM {{ source('jake', 'raw_beach_data') }} b
    WHERE b.turbidity IS NOT NULL AND b.turbidity >= 0
)
SELECT
    d.month,
    AVG(d.turbidity) AS avg_turbidity,
    COALESCE(STDDEV(d.turbidity), 0) AS stddev_turbidity,
    COUNT(*) AS num_samples
FROM DataWithMonthColumn d
GROUP BY d.month
HAVING COUNT(*) > 10
ORDER BY d.month
