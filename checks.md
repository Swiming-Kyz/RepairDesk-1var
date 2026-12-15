# Перевірка критеріїв приймання (FR-01)

## Ситуація 1: AC-01 (Успішне призначення)
* **Вхідні дані:**
  * Заявка: `{"id": 101, "category": "electrical", "status": "new", "technician_id": None}`
  * Майстер: `{"id": 1, "specialty": "electrical", "active": True}`
* **Очікуваний результат:** `technician_id` стає `1`, статус заявки змінюється на `in_progress`.
* **Фактичний результат:** `{'success': True, 'reason': 'Майстра успішно призначено', 'ticket': {'id': 101, 'category': 'electrical', 'status': 'in_progress', 'technician_id': 1}}`
* **Статус:** **PASS**

---

## Ситуація 2: AC-02 (Невідповідність спеціалізації)
* **Вхідні дані:**
  * Заявка: `{"id": 102, "category": "electrical", "status": "new", "technician_id": None}`
  * Майстер: `{"id": 2, "specialty": "mechanical", "active": True}`
* **Очікуваний результат:** Відмова з причиною невідповідності спеціалізації; заявка залишається зі статусом `new` та `technician_id: None`.
* **Фактичний результат:** `{'success': False, 'reason': "Невідповідність спеціалізації: заявка 'electrical', майстер 'mechanical'", 'ticket': {'id': 102, 'category': 'electrical', 'status': 'new', 'technician_id': None}}`
* **Статус:** **PASS**

---

## Ситуація 3: AC-03 (Неактивний майстер)
* **Вхідні дані:**
  * Заявка: `{"id": 103, "category": "electrical", "status": "new", "technician_id": None}`
  * Майстер: `{"id": 3, "specialty": "electrical", "active": False}`
* **Очікуваний результат:** Відмова з причиною, що майстер неактивний; заявка залишається без змін (`status: "new"`, `technician_id: None`).
* **Фактичний результат:** `{'success': False, 'reason': 'Майстер неактивний (active = False)', 'ticket': {'id': 103, 'category': 'electrical', 'status': 'new', 'technician_id': None}}`
* **Статус:** **PASS**