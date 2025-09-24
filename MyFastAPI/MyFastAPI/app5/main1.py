from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import mimetypes
import pathlib


class HTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        pr_url = urllib.parse.urlparse(self.path)
        self.response = 200

        if self.path == '/':
            self.path_h = "index.html"
            self.send_html()
        elif self.path == '/add_music':
            self.path_h = 'contact.html'
            self.send_html()
        else:
            if pathlib.Path().joinpath(pr_url.path[1:]).exists():
                self.send_static()
                return
            self.path_h = 'error.html'
            self.response = 404
            self.send_html()

    def send_html(self):
        with open(self.path_h, "rb") as file:
            content = file.read()
        self.send_response(self.response)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(content)


    def send_static(self):
        self.send_response(200)
        mt = mimetypes.guess_type(self.path)
        if mt[0]:
            self.send_header('Content-type', mt[0])
        else:
            self.send_header("Content-type", 'application/octet-stream')
        self.end_headers()

        try:
            with open(f'.{self.path}', 'rb') as file:
                self.wfile.write(file.read())
        except FileNotFoundError:
            self.path = 'error.html'
            self.response = 404
            self.send_html()

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8')

        print(f"Received POST data: {post_data}")

        form_data = urllib.parse.parse_qs(post_data)
        field_value = form_data.get('new_song', [''])[0]

        print(f"Parsed field value: {field_value}")

        with open('postgres.txt', 'a') as f:
            f.write('\n' + field_value)

        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()


    # def do_POST(self):
    #
    #     if self.path == '/add_music':
    #         self.path = 'index.html'
    #         self.response = 302
    #
    #         content_length = int(self.headers.get('Content-Length', 0))
    #         post_data = self.rfile.read(content_length).decode('utf-8')
    #         parsed_data = urllib.parse.parse_qs(post_data)
    #
    #         print(parsed_data)
    #
    #         self.send_response(self.response)
    #         self.send_header('Location', '/')
    #         self.end_headers()
    #
    #     else:
    #         self.path = 'error.html'
    #         self.response = 404
    #         with open(self.path, "rb") as file:
    #             content = file.read()
    #         self.send_header("Content-type", "text/html")
    #         self.end_headers()
    #         self.wfile.write(content)


def run(server_class=HTTPServer, handler_class=HTTPHandler):

    server_address = ("", 8000)
    httpd = server_class(server_address, handler_class)

    httpd.serve_forever()


if __name__ == "__main__":
    run()
