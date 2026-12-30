-- Vendors by residual tier
SELECT residual_tier, COUNT(*) FROM vendor_scores GROUP BY 1 ORDER BY 2 DESC;
-- Average residual risk and Critical/High count by category
SELECT category, ROUND(AVG(residual_score),1),
       SUM(residual_tier IN ('Critical','High'))
FROM vendor_scores GROUP BY 1 ORDER BY 2 DESC;
-- Priority reviews: high inherent risk with weak controls
SELECT COUNT(*) FROM vendor_scores
WHERE inherent_score >= 55 AND control_score < 50;
