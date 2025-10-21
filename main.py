# http


# tcp - port
# ip - IP address

# пара ip_address - port - это называется сокет (socket)
# бывает 2 типа сокетов: клиентский и серверный

import socket


URLS = {
    "/": "index.html",
    "/about": "about.html",
}


def load_html(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


def parse_request(request):
    parsed = request.split(" ")

    method = parsed[0]
    path = parsed[1]
    return method, path


def generate_headers(method, url):
    if not method == "GET":
        return "HTTP/1.1 405 Method Not Allowed\nContent-Type: text/html\n\n", 405

    if url not in URLS:
        return "HTTP/1.1 404 Not Found\nContent-Type: text/html\n\n", 404

    return "HTTP/1.1 200 OK\nContent-Type: text/html\n\n", 200


def generate_content(code, url):
    if code == 200:
        filename = URLS[url]
        content = load_html(filename)
        return content if content else "Error loading page"
    elif code == 404:
        content = load_html("404.html")
        return content if content else "Not Found"
    elif code == 405:
        return "Method Not Allowed"


def generate_response(request):
    method, url = parse_request(request)
    headers, code = generate_headers(method, url)

    body = generate_content(code, url)

    return headers + body


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("localhost", 8000))

    server_socket.listen()

    while True:
        client_socket, client_address = server_socket.accept()
        request = client_socket.recv(1024)
        print(request)
        print("--------------------------------")
        print(client_address)

        response = generate_response(request.decode("utf-8"))

        client_socket.sendall(response.encode("utf-8"))
        client_socket.close()


if __name__ == "__main__":
    main()
