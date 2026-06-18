import firebase_admin
from firebase_admin import credentials, firestore
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os
import json

if not firebase_admin._apps:
    try:
        key_json = st.secrets["FIREBASE_KEY"]
        cred_dict = json.loads(key_json)
        cred = credentials.Certificate(cred_dict)
        firebase_admin.initialize_app(cred)
    except Exception:
        key_path = os.getenv("FIREBASE_KEY", "serviceAccountKey.json")
        if os.path.exists(key_path):
            cred = credentials.Certificate(key_path)
            firebase_admin.initialize_app(cred)
        else:
            st.error("Ошибка: файл serviceAccountKey.json не найден, и секреты не настроены.")
            st.stop()

db = firestore.client()

st.set_page_config(page_title="Опрос: Удаленная работа", layout="wide")
st.title("Опрос: Отношение к удаленной работе")
st.markdown("Заполните форму из 50 вопросов")

with st.form("survey_form"):

    q1 = st.number_input("1. Ваш возраст", min_value=14, max_value=80, step=1)
    q2 = st.radio("2. Ваш пол", ["Мужской", "Женский", "Предпочитаю не отвечать"])
    q3 = st.text_input("3. Ваш город")
    q4 = st.radio("4. Уровень образования",
                  ["Среднее", "Среднее специальное", "Высшее", "Другое"])
    q5 = st.radio("5. Сфера вашей деятельности",
                  ["IT", "Образование", "Финансы", "Маркетинг",
                   "Менеджмент", "Дизайн", "Другое"])

    q6 = st.radio("6. Работали ли вы удаленно?", ["Да", "Нет"])
    q7 = st.radio("7. Как долго вы работаете удаленно?",
                  ["Менее 6 месяцев", "6-12 месяцев", "1-2 года", "Более 2 лет"])
    q8 = st.radio("8. Какой формат работы вам ближе?",
                  ["Только офис", "Только удаленка", "Смешанный формат"])
    q9 = st.number_input("9. Сколько дней в неделю вы работаете удаленно?",
                         min_value=0, max_value=7, step=1)
    q10 = st.radio("10. Работодатель предоставляет вам удаленный формат?",
                   ["Да, полностью", "Да, частично", "Нет, по моей инициативе", "Не работаю"])

    q11 = st.slider("11. Оцените свою продуктивность на удаленке (1-10)", 1, 10, 5)
    q12 = st.slider("12. Оцените продуктивность в офисе (1-10)", 1, 10, 5)
    q13 = st.radio("13. Где вы продуктивнее?",
                   ["На удаленке", "В офисе", "Одинаково"])
    q14 = st.multiselect("14. Что помогает вам работать продуктивно дома?",
                         ["Тишина", "Музыка", "Четкий график", "Отдельная комната",
                          "Перерывы на отдых", "Ничего"])
    q15 = st.multiselect("15. Что мешает вам работать дома?",
                         ["Домашние дела", "Шум", "Отвлечение на телефон",
                          "Семья", "Лень", "Ничего"])
    q16 = st.radio("16. Соблюдаете ли вы рабочий график дома?",
                   ["Да, строго", "Иногда", "Нет"])
    q17 = st.number_input("17. Во сколько вы обычно начинаете работу?",
                          min_value=0, max_value=23, step=1)
    q18 = st.number_input("18. Во сколько вы обычно заканчиваете работу?",
                          min_value=0, max_value=23, step=1)
    q19 = st.slider("19. Сколько часов в день вы реально работаете?", 1, 12, 8)
    q20 = st.radio("20. Делаете ли вы перерывы в течение дня?",
                   ["Да, регулярно", "Иногда", "Редко", "Нет"])

    q21 = st.multiselect("21. Какие инструменты вы используете для общения?",
                         ["Telegram", "WhatsApp", "Slack", "Zoom",
                          "Microsoft Teams", "Email", "Другое"])
    q22 = st.radio("22. Как часто вы участвуете в видеозвонках?",
                   ["Каждый день", "Несколько раз в неделю", "Редко", "Никогда"])
    q23 = st.slider("23. Насколько удобно вам общаться с коллегами удаленно (1-10)?",
                    1, 10, 5)
    q24 = st.radio("24. Возникают ли проблемы с пониманием задач?",
                   ["Да, часто", "Иногда", "Редко", "Нет"])
    q25 = st.radio("25. Как быстро коллеги отвечают на ваши сообщения?",
                   ["Мгновенно", "В течение часа", "В течение дня", "Долго"])
    q26 = st.radio("26. Чувствуете ли вы себя частью команды?",
                   ["Да", "Иногда", "Редко", "Нет"])
    q27 = st.multiselect("27. Какие проблемы в коммуникации вы замечали?",
                         ["Плохой звук", "Задержки связи", "Непонятные сообщения",
                          "Много лишних звонков", "Нет проблем"])
    q28 = st.radio("28. Предпочитаете ли вы голосовые или текстовые сообщения?",
                   ["Голосовые", "Текстовые", "Одинаково"])
    q29 = st.radio("29. Проводите ли вы совещания с включенной камерой?",
                   ["Всегда", "Часто", "Иногда", "Никогда"])
    q30 = st.slider("30. Оцените качество корпоративной связи (1-10)", 1, 10, 5)

    q31 = st.radio("31. Где вы обычно работаете дома?",
                   ["Отдельный кабинет", "Кухонный стол", "Диван/кровать",
                    "Коворкинг", "Другое"])
    q32 = st.radio("32. Есть ли у вас удобное кресло?",
                   ["Да, офисное", "Да, обычное", "Нет"])
    q33 = st.radio("33. Каким компьютером вы пользуетесь?",
                   ["Рабочий ноутбук", "Личный ноутбук",
                    "Стационарный ПК", "Планшет", "Другое"])
    q34 = st.radio("34. Качество вашего интернета",
                   ["Отличное", "Хорошее", "Среднее", "Плохое"])
    q35 = st.radio("35. Есть ли у вас второй монитор?",
                   ["Да", "Нет"])
    q36 = st.radio("36. Есть ли у вас наушники с микрофоном?",
                   ["Да", "Нет"])
    q37 = st.multiselect("37. Какой техники вам не хватает для работы?",
                         ["Монитор", "Кресло", "Стол", "Наушники",
                          "Веб-камера", "Принтер", "Ничего"])
    q38 = st.radio("38. Оплачивает ли работодатель ваше оборудование?",
                   ["Да, полностью", "Частично", "Нет"])

    q39 = st.slider("39. Оцените уровень стресса при удаленной работе (1-10)",
                    1, 10, 5)
    q40 = st.radio("40. Стало ли у вас болеть спина или шея?",
                   ["Да, часто", "Иногда", "Нет"])
    q41 = st.radio("41. Удается ли вам отделять работу от личной жизни?",
                   ["Да", "Иногда", "Нет"])
    q42 = st.radio("42. Работаете ли вы в выходные?",
                   ["Да, регулярно", "Иногда", "Нет"])
    q43 = st.slider("43. Оцените качество вашего сна (1-10)", 1, 10, 5)
    q44 = st.radio("44. Занимаетесь ли вы спортом?",
                   ["Да, регулярно", "Иногда", "Нет"])
    q45 = st.multiselect("45. Что вы делаете для отдыха?",
                         ["Прогулки", "Спорт", "Чтение", "Игры",
                          "Сон", "Соцсети", "Ничего"])

    q46 = st.radio("46. Хотели бы вы и дальше работать удаленно?",
                   ["Да, всегда", "Да, но иногда в офисе",
                    "Только в офисе", "Затрудняюсь ответить"])
    q47 = st.radio("47. Готовы ли вы к переезду ради удаленной работы?",
                   ["Да", "Возможно", "Нет"])
    q48 = st.slider("48. Насколько вы довольны удаленным форматом (1-10)?",
                    1, 10, 5)
    q49 = st.text_area("49. Что бы вы изменили в своем удаленном рабочем процессе?")
    q50 = st.text_area("50. Дополнительные комментарии (необязательно)")

    submitted = st.form_submit_button("Отправить ответы")

if submitted:
    if not q3:
        st.warning("Пожалуйста, укажите ваш город (вопрос 3).")
    else:
        record = {
            "age": int(q1),
            "gender": q2,
            "city": q3,
            "education": q4,
            "field": q5,
            "worked_remotely": q6,
            "duration": q7,
            "preferred_format": q8,
            "days_per_week": int(q9),
            "employer_provided": q10,
            "productivity_remote": int(q11),
            "productivity_office": int(q12),
            "more_productive": q13,
            "helps_productivity": q14,
            "hurts_productivity": q15,
            "follows_schedule": q16,
            "start_hour": int(q17),
            "end_hour": int(q18),
            "real_hours": int(q19),
            "takes_breaks": q20,
            "comm_tools": q21,
            "video_calls_freq": q22,
            "comm_convenience": int(q23),
            "task_clarity": q24,
            "reply_speed": q25,
            "team_feeling": q26,
            "comm_problems": q27,
            "msg_preference": q28,
            "camera_on": q29,
            "comm_quality": int(q30),
            "workspace": q31,
            "chair": q32,
            "computer": q33,
            "internet": q34,
            "second_monitor": q35,
            "headphones": q36,
            "missing_equipment": q37,
            "equipment_paid": q38,
            "stress_level": int(q39),
            "back_pain": q40,
            "work_life_balance": q41,
            "works_weekends": q42,
            "sleep_quality": int(q43),
            "sports": q44,
            "rest_activities": q45,
            "future_remote": q46,
            "relocation": q47,
            "satisfaction": int(q48),
            "changes": q49,
            "comments": q50,
            "timestamp": datetime.utcnow()
        }
        try:
            db.collection("responses").add(record)
            st.success("Спасибо! Ваши ответы сохранены.")
        except Exception as e:
            st.error(f"Ошибка сохранения: {e}")

st.markdown("---")
if st.checkbox("Показать аналитику"):
    docs = db.collection("responses").stream()
    data = [doc.to_dict() for doc in docs]

    if not data:
        st.info("Пока нет ответов.")
    else:
        df = pd.DataFrame(data)
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        st.subheader("Сводка по ответам")
        st.dataframe(df.head(20))

        st.subheader("Распределение удовлетворенности удаленкой")
        fig1 = px.histogram(df, x="satisfaction", nbins=10,
                            title="Оценка удовлетворенности (1-10)")
        st.plotly_chart(fig1, use_container_width=True)

        st.subheader("Где продуктивнее")
        fig2 = px.pie(df, names="more_productive",
                      title="Где сотрудники продуктивнее")
        st.plotly_chart(fig2, use_container_width=True)

        st.subheader("Качество интернета")
        fig3 = px.histogram(df, x="internet",
                            title="Оценка качества интернета")
        st.plotly_chart(fig3, use_container_width=True)

        st.subheader("Будущее формата")
        fig4 = px.histogram(df, x="future_remote",
                            title="Планы на удаленную работу")
        st.plotly_chart(fig4, use_container_width=True)

        st.subheader("Уровень стресса")
        fig5 = px.histogram(df, x="stress_level", nbins=10,
                            title="Уровень стресса (1-10)")
        st.plotly_chart(fig5, use_container_width=True)