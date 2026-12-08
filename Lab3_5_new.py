conference = ("Python в инженерных задачах", "15.10.2026", "аудитория 204")
applications = [102, 117, 131, 145, 156, 160]
registered = {102, 117, 131, 145}
participants = {
    102: "Анна Орлова",
    117: "Иван Петров",
    131: "Елена Смирнова",
    145: "Дмитрий Соколов"
}

print(f"Параметры конференции: «{conference[0]}», {conference[1]}, {conference[2]}")
print("Заявки в порядке поступления:", ", ".join(map(str, applications)))
print("Зарегистрированные участники:", ", ".join(map(str, sorted(registered))))
print("Участники:", "; ".join(f"{uid} - {name}" for uid, name in participants.items()))
print()

applications.append(174)
check_id = 131
is_registered = "да" if check_id in registered else "нет"
target_id = 117

print("После добавления заявки:", ", ".join(map(str, applications)))
print(f"Участник {check_id} зарегистрирован: {is_registered}")
print(f"ФИО участника {target_id}: {participants[target_id]}")
