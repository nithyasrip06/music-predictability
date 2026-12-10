import os
import requests

def download_dir(dest: str, repo: str, repo_path: str):
    url = f"https://api.github.com/repos/{repo}/contents/{repo_path}"
    resp = requests.get(url)
    if not resp.ok:
        print(f"Failure got: {resp}")
        return

    items = resp.json()
    os.makedirs(dest, exist_ok=True)

    for item in items:
        dest_path = os.path.join(dest, item["name"])
        if item["type"] == "file":
            download_url = item["download_url"]
            print(f"Downloading: {item['path']}...")
            
            download_resp = requests.get(download_url)
            if download_resp.ok:
                with open(dest_path, "wb") as f:
                    f.write(download_resp.content)
            else:
                print(f"Failed to download: {item['name']}")
                
        elif item["type"] == "dir":
            download_dir(dest=dest_path, repo=repo, repo_path=item["path"])

if __name__ == '__main__':
    dest = '/data/'
    repo = 'utdata/rwd-billboard-data'
    repo_path = 'data-scraped/hot-100'

    download_dir(dest='data/', repo=repo, repo_path=repo_path)
    print(f"Downloaded all data into {dest}")