SELECT
    dataset_name,
    rule_name,
    column_name,
    COUNT(*) AS total_ocorrencias
FROM audit.data_quality_issues
GROUP BY dataset_name, rule_name, column_name
ORDER BY total_ocorrencias DESC;
