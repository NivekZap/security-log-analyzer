🔐 Security Log Analyzer with Machine Learning
📌 Descripción

Este proyecto implementa un sistema de análisis de logs web orientado a detección temprana de amenazas, combinando reglas heurísticas y Machine Learning, siguiendo prácticas reales de un Security Operations Center (SOC).

🎯 Objetivos

Detectar intentos de fuerza bruta

Identificar SQL Injection

Descubrir patrones anómalos mediante ML

Demostrar análisis defensivo y auditable

🧠 Arquitectura
Logs crudos
   ↓
Parseo y normalización
   ↓
Reglas de seguridad (Brute Force / SQLi)
   ↓
Modelo ML (Isolation Forest)
   ↓
Alertas SOC

🛠️ Tecnologías

Python 3
Pandas
Scikit-learn
Regex
Bash 

🚨 Tipos de detección
Tipo	Técnica
Brute Force	Conteo de intentos por IP
SQL Injection	Detección de patrones
Anomalías	Isolation Forest
⚠️ Limitaciones

No reemplaza un SIEM

Puede generar falsos positivos

Dataset pequeño (educativo)

🔮 Mejoras futuras

Features adicionales (user-agent, tiempo)

Dashboard visual

Integración con SIEM

Alertas en tiempo real

 Fuentes de logs compatibles:

Apache / Nginx

Aplicaciones web (custom logs)

Sistemas Linux (auth logs)

Firewalls / WAF

Cloud (AWS / Azure)