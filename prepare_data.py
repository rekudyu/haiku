import requests
from tqdm import tqdm
import time

def download_dataset(url, filename):
    response = requests.get(url, stream=True)
    dataset_size = int(response.headers.get('content-length', 0))

    with tqdm(total=dataset_size, unit='B', unit_scale=True, desc=filename) as progress_bar:
        with open(filename, 'w', encoding='utf-8') as f:
            for chunk in response.iter_content(chunk_size=1024):
                f.write(chunk.decode("utf-8"))
                progress_bar.update(len(chunk))


def read_dataset(filename):
    with open(filename,'r', encoding="utf-8") as f:
        return f.read()

download_dataset("https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt", "tiny_shakespear.txt")
data = read_dataset("tiny_shakespear.txt")

print(f"Fist 10 character of the data: {data[:10]}")