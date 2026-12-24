DROP VIEW IF EXISTS scored;
CREATE VIEW scored AS
SELECT *, outcome='Correct' AS correct,
  outcome NOT IN ('Correct','Other error') AS matched,
  CASE WHEN outcome NOT IN ('Correct','Other error') AND
    ROW_NUMBER() OVER (PARTITION BY student,topic,outcome ORDER BY week,item)>1
    THEN 1 ELSE 0 END AS repeated
FROM attempts;

DROP VIEW IF EXISTS learners;
CREATE VIEW learners AS
WITH rates AS (
 SELECT student,cohort,
  AVG(correct) FILTER (WHERE week<=4)*100 AS baseline,
  AVG(correct) FILTER (WHERE week>4)*100 AS followup
 FROM scored GROUP BY student,cohort
)
SELECT *, followup-baseline AS gain,
 CASE WHEN baseline<50 THEN 'Support' WHEN baseline<75 THEN 'Developing'
 ELSE 'Proficient' END AS segment FROM rates;

DROP VIEW IF EXISTS comparison;
CREATE VIEW comparison AS
SELECT cohort,COUNT(*) AS students,ROUND(AVG(baseline),2) AS pre,
 ROUND(AVG(followup),2) AS post,ROUND(AVG(gain),2) AS gain_pp,
 ROUND(100*AVG(gain>0.000001),2) AS improved_pct
FROM learners GROUP BY cohort;

DROP VIEW IF EXISTS difficulty;
CREATE VIEW difficulty AS
SELECT topic,COUNT(*) AS attempts,ROUND(100*AVG(correct),2) AS accuracy,
 ROUND(AVG(seconds),1) AS mean_seconds FROM scored GROUP BY topic ORDER BY accuracy;
