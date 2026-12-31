select * from {{ ref('cohort_retention') }}
where retention <= 0 or retention > 1 or months_since < 0
