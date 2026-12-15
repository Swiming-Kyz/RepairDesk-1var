def assign_technician(ticket: dict, technician: dict) -> dict:
    # Перевірка початкового стану заявки
    if ticket.get("status") != "new" or ticket.get("technician_id") is not None:
        return {
            "success": False,
            "reason": "Заявка не є новою або вже має призначеного майстра",
            "ticket": ticket
        }

    # Перевірка активності майстра
    if not technician.get("active"):
        return {
            "success": False,
            "reason": "Майстер неактивний (active = False)",
            "ticket": ticket
        }

    # Перевірка правила варіанта (точний збіг category та specialty)
    if ticket.get("category") != technician.get("specialty"):
        return {
            "success": False,
            "reason": f"Невідповідність спеціалізації: заявка '{ticket.get('category')}', майстер '{technician.get('specialty')}'",
            "ticket": ticket
        }

    # Успішне призначення
    ticket["technician_id"] = technician["id"]
    ticket["status"] = "in_progress"

    return {
        "success": True,
        "reason": "Майстра успішно призначено",
        "ticket": ticket
    }


if __name__ == "__main__":
    # AC-01: Активний майстер із electrical для заявки electrical
    ticket_1 = {"id": 101, "category": "electrical", "status": "new", "technician_id": None}
    tech_1 = {"id": 1, "specialty": "electrical", "active": True}
    print("AC-01:", assign_technician(ticket_1, tech_1))

    # AC-02: Активний майстер із mechanical для заявки electrical
    ticket_2 = {"id": 102, "category": "electrical", "status": "new", "technician_id": None}
    tech_2 = {"id": 2, "specialty": "mechanical", "active": True}
    print("AC-02:", assign_technician(ticket_2, tech_2))

    # AC-03: Неактивний майстер із electrical для заявки electrical
    ticket_3 = {"id": 103, "category": "electrical", "status": "new", "technician_id": None}
    tech_3 = {"id": 3, "specialty": "electrical", "active": False}
    print("AC-03:", assign_technician(ticket_3, tech_3))