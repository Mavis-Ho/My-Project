import functools
import http.server
import os
import socketserver
import webbrowser

PORT = 8765


class BoardHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def do_GET(self):
        if self.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def log_message(self, format, *args):
        pass


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(base_dir, "index.html")
    if not os.path.exists(html_path):
        print(f"❌ 找不到 {html_path}，請確認 index.html 與 .py 放在同一個資料夾。")
        return

    with socketserver.TCPServer(("127.0.0.1", PORT), BoardHandler) as httpd:
        url = f"http://127.0.0.1:{PORT}/"
        print(f"✅ 監考看板已啟動：{url}")
        print("按 Ctrl+C 可停止伺服器。")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n已停止監考看板伺服器。")


if __name__ == "__main__":
    main()