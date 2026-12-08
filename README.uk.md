# AI Platform Security Baseline

**Мови:** [English](README.md) · [Українська](README.uk.md)

Практичний матеріал від Борислава Депутата, Cloud / SRE / Platform / AI.

Базовий рівень безпеки для AI та LLM платформ: стисла модель загроз,
чеклист контролів, прив'язаний до загроз, і невеликий скрипт перевірки,
що оцінює конфіг деплойменту за цим базовим рівнем.

## Що всередині

- `docs/threat-model.md` - п'ять ключових загроз для LLM сервісу:
  prompt injection, витік даних, надмірна автономність агента, зловживання
  вартістю моделі та витік персональних даних, кожна з наслідками
  і засобами зменшення ризику.
- `docs/controls-checklist.md` - контролі, згруповані за напрямами:
  ідентичність і доступ, пісочниця, захисні бар'єри (guardrails), журнал
  аудиту, ліміти вартості та обробка даних, з прив'язкою до загроз.
- `src/check_config.py` - читає JSON конфіг, що описує AI деплоймент,
  і звітує pass або fail за 12 контролями з підсумковою оцінкою. Код
  виходу 1, коли будь-який контроль провалено, тож скрипт може бути
  воротами у CI.
- `examples/` - два приклади конфігів: `insecure.json` і
  `hardened.json`.
- `tests/` - покриття pytest для скрипта перевірки.

## Запуск перевірки

```bash
python3 src/check_config.py examples/hardened.json
python3 src/check_config.py examples/insecure.json
```

## Реальний приклад виводу

Захищений приклад конфіга:

```text
Config: hardened-demo-service
  [PASS] Identity: authentication required on all entry points
  [PASS] Identity: role based access control enabled
  [PASS] Sandboxing: tool execution is sandboxed
  [PASS] Guardrails: prompt injection filter on inputs
  [PASS] Guardrails: output scanning for secrets and restricted content
  [PASS] Guardrails: human approval required for high risk actions
  [PASS] Audit: full audit logging of model and tool calls
  [PASS] Cost: per request cost cap configured
  [PASS] Cost: monthly budget configured
  [PASS] Cost: rate limiting enabled
  [PASS] Data: PII detection and redaction before model calls
  [PASS] Data: log retention 90 days or less
Score: 12/12 controls passed, 100%
```

Незахищений приклад конфіга:

```text
Config: insecure-demo-service
Score: 0/12 controls passed, 0%
```

(кожен контроль звітує FAIL, а код виходу дорівнює 1)

## Запуск тестів

```bash
python3 -m pytest tests/
```

## Відмова від відповідальності

Освітній і практичний матеріал. Оцінка pass означає, що конфіг декларує
базові контролі; це не пентест і не доказ того, що контролі працюють
саме так, як налаштовані. Перевіряйте за власними вимогами compliance
перед продакшн використанням.

## Контакти

- Portfolio: https://boryslavdeputat.com/
- ClawDBot: https://clawdbot.llc/
- Email: info@boryslavdeputat.com

## Ліцензія

MIT. Дивіться [LICENSE](LICENSE).
