import os
import requests
import pandas as pd
from bs4 import BeautifulSoup


def download_song(query, save_path):
    search_url = f"https://rus.hitmotop.com/search?q={query.replace(' ', '+')}"
    r = requests.get(search_url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")

    # Находим первую ссылку на трек
    link_tag = soup.find("a", {"class": "track__download-btn"})
    if not link_tag:
        print(f"❌ Не найден трек: {query}")
        return False

    song_url = link_tag.get("href")
    if not song_url.startswith("http"):
        song_url = "https://rus.hitmotop.com" + song_url

    # Скачивание mp3
    song_data = requests.get(song_url, headers={"User-Agent": "Mozilla/5.0"}).content
    with open(save_path, "wb") as f:
        f.write(song_data)
    print(f"✅ Скачано: {save_path}")
    return True


def parse_excel(file_path, output_dir="Музыка", header=True):
    # Если есть заголовки
    if header:
        df = pd.read_excel(file_path)
        col_a, col_b, col_c = df.columns[:3]  # первые три столбца
    else:
        df = pd.read_excel(file_path, header=None)
        col_a, col_b, col_c = 0, 1, 2

    for _, row in df.iterrows():
        folder_num = str(row[col_a])
        track_num = str(row[col_b])
        track_name = str(row[col_c])

        folder_path = os.path.join(output_dir, folder_num)
        os.makedirs(folder_path, exist_ok=True)

        save_path = os.path.join(folder_path, f"{track_num}.mp3")
        if not os.path.exists(save_path):
            download_song(track_name, save_path)


if __name__ == "__main__":
    excel_file = "podborka.xlsx"  # название в кавычках замените на название вашей реальны таблицы с сохранение расширения на конце (.xlsx)
    parse_excel(excel_file)
