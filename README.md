# Campaign report

Скрипт читає погодинну статистику кампанії з CSV і виводить у консоль:

- години, де abandon_rate_pct перевищує 3;
- години, де avg_talk_time_sec відхиляється від медіани по всіх годинах більш ніж на 40%

## Запуск

З кореневої папки репозиторію:

```bash
python3 campaign_report.py
```

Дані мають лежати у файлі `attachments/case4_outbound_campaign_hourly.csv`.