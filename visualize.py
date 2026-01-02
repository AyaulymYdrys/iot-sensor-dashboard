import sqlite3
import pandas as pd
import plotly.express as px
import webbrowser
import os

# Подключение к базе
conn = sqlite3.connect("sensor_data.db")
df = pd.read_sql("SELECT * FROM sensor_data", conn)
conn.close()

# Преобразуем timestamp в datetime и убираем дубликаты
df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.drop_duplicates()

# Создаем график
fig = px.line(
    df,
    x="timestamp",
    y=["temperature", "humidity"],
    title="IoT Sensor Data Visualization"
)

# Сохраняем график в HTML
html_file = "sensor_graph.html"
fig.write_html(html_file)
print(f"График сохранён в {html_file}")

# Открываем HTML вручную через Safari
# Проверяем путь
path = os.path.abspath(html_file)
webbrowser.get("safari").open(f"file://{path}")
if df.empty:
    print("Нет данных для визуализации")
    exit()

